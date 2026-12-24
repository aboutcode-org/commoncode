#
# Copyright (c) nexB Inc. and others. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/aboutcode-org/commoncode for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

from io import BytesIO
from urllib import request
from urllib.error import URLError

from commoncode import fetch


def test_ping_url_closes_successful_response(monkeypatch):
    response = BytesIO()
    monkeypatch.setattr(request, "urlopen", lambda url: response)

    assert fetch.ping_url("https://example.invalid")
    assert response.closed


def test_ping_url_returns_false_for_unreachable_url(monkeypatch):
    def unavailable(url):
        raise URLError("unreachable")

    monkeypatch.setattr(request, "urlopen", unavailable)

    assert not fetch.ping_url("https://example.invalid")
