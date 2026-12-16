#
# Copyright (c) nexB Inc. and others. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/aboutcode-org/commoncode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

import unittest

import click
from click.testing import CliRunner

from commoncode.cliutils import PluggableCommandLineOption
from commoncode.cliutils import validate_option_dependencies


class TestOptionDependencies(unittest.TestCase):
    def invoke(self, *args, required=("format_name", "output_file")):
        @click.command()
        @click.option("--report", is_flag=True, cls=PluggableCommandLineOption,
                      required_options=required)
        @click.option("--format-name")
        @click.pass_context
        def scan(ctx, **kwargs):
            validate_option_dependencies(ctx)

        return CliRunner().invoke(scan, args)

    def test_unregistered_dependency_reports_option_name(self):
        result = self.invoke("--report", "--format-name", "json")
        self.assertEqual(result.exit_code, 2, result.exception)
        self.assertIn("--report", result.output)
        self.assertIn("--format-name", result.output)
        self.assertIn("missing --output-file", result.output)

    def test_all_unregistered_dependencies_are_named(self):
        result = self.invoke("--report", required=("output_file", "input_dir"))
        self.assertEqual(result.exit_code, 2, result.exception)
        self.assertIn("missing --output-file, --input-dir", result.output)

    def test_unused_option_requires_nothing(self):
        self.assertEqual(self.invoke().exit_code, 0)

    def test_registered_dependency_without_a_value(self):
        result = self.invoke("--report", required=("format_name",))
        self.assertEqual(result.exit_code, 2)
        self.assertIn("missing --format-name", result.output)

    def test_satisfied_dependency(self):
        result = self.invoke("--report", "--format-name", "json", required=("format_name",))
        self.assertEqual(result.exit_code, 0)


if __name__ == "__main__":
    unittest.main()
