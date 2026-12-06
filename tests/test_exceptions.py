# MIT License
#
# Copyright (C) 2024 The Little Hackers.  All rights reserved.
#
# Permission is hereby granted, free of charge, to any person obtaining
# a copy of this software and associated documentation files (the
# "Software"), to deal in the Software without restriction, including
# without limitation the rights to use, copy, modify, merge, publish,
# distribute, sublicense, and/or sell copies of the Software, and to
# permit persons to whom the Software is furnished to do so, subject to
# the following conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
# CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
# TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
# SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

from enum import StrEnum
from enum import auto

import pytest

from thelittlehackers.exceptions import ErrorCodeException


class SampleErrorCode(StrEnum):
    SAMPLE_ERROR = auto()


class SampleException(ErrorCodeException):
    def __init__(self, item_id: int):
        super().__init__(
            f"The item {item_id} is not found.",
            SampleErrorCode.SAMPLE_ERROR
        )
        self.item_id = item_id


def test_message_and_error_code():
    exception = ErrorCodeException('Something failed.', SampleErrorCode.SAMPLE_ERROR)

    assert str(exception) == 'Something failed.'
    assert exception.message == 'Something failed.'
    assert exception.error_code == SampleErrorCode.SAMPLE_ERROR


def test_detail_includes_public_attributes():
    exception = SampleException(42)

    assert exception.detail == {
        'item_id': 42,
        'error_code': SampleErrorCode.SAMPLE_ERROR,
        'message': 'The item 42 is not found.',
    }


def test_detail_excludes_private_attributes():
    exception = ErrorCodeException('Something failed.', SampleErrorCode.SAMPLE_ERROR)

    assert set(exception.detail) == {'error_code', 'message'}


def test_exception_can_be_raised_and_caught():
    with pytest.raises(ErrorCodeException) as context:
        raise SampleException(7)

    assert context.value.error_code == SampleErrorCode.SAMPLE_ERROR
