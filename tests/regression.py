#!/usr/bin/env python3
from testflows.core import *

from helpers.argparser import argparser
from helpers.cluster import Cluster
from requirements.requirements import *

xfails = {
    # test_operator.py
    "/regression/test_operator/test_010021*": [(Fail, "Storage test is flaky on github")],
    "/regression/test_operator/test_010082_1*": [(Fail, "Canary via CHIT injection does not work")],
}

ffails = {
    "/regression/test_operator/test_010032*": (Skip, "Rolling update downgrades to 25.3, which cannot read 26.8 parts and hangs"),
    "/regression/test_operator/test_010016_1*": (Skip, "26.8 rejects unknown config element 'models_config' (UNKNOWN_ELEMENT_IN_CONFIG), pod crashloops"),
    "/regression/test_operator/test_010051*": (Skip, "26.8 reports per-CPU async metrics as one row with key_values map and NaN value, no OS*CPU<N> names"),
    "/regression/test_operator/test_010013_1*": (Skip, "Antalya rejects ENGINE=S3 without explicit creds in user queries (Code 497), needs NOSIGN or s3_allow_server_credentials_in_user_queries=1"),
}


@TestSuite
@XFails(xfails)
@FFails(ffails)
@ArgumentParser(argparser)
@Specifications(QA_SRS026_ClickHouse_Operator)
def regression(self, native, keeper_type, fips140_mode):
    """ClickHouse Operator test regression suite."""

    def run_features():
        features = [
            "e2e.test_metrics_exporter",
            "e2e.test_operator",
        ]
        for feature_name in features:
            Feature(run=load(feature_name, "test"))

    self.context.native = native
    self.context.keeper_type = keeper_type
    self.context.fips140_mode = "only"

    if native:
        run_features()
    else:
        with Cluster():
            run_features()


if main():
    regression()
