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
from typing import Any
from typing import TypeVar


# Define a TypeVar bound to a string enumeration of error codes.
T = TypeVar('T', bound=StrEnum)


class ErrorCodeException(Exception):
    """
    Base exception class for application errors.

    This exception standardizes error handling by encapsulating both a
    human-readable message and a machine-readable error code.  It also
    provides a `detail` property that exposes all public attributes of the
    exception in a dictionary format, making it suitable for API responses
    (e.g., FastAPI `HTTPException`).
    """
    def __init__(
            self,
            message: str,
            error_code: T
    ):
        """
        Build an ``ErrorCodeException`` instance.


        :param message: The human-readable description of the error.

        :param error_code: The machine-readable error code used to identify
            the type of error programmatically.
        """
        super().__init__(message)
        self.__message = message
        self.__error_code = error_code

    @property
    def detail(self) -> dict[str, Any]:
        """
        Return a dictionary containing:

        - All public attributes of the exception instance
        - The `message` and `error_code` fields

        This structure is intended for use in API error responses.


        :return: The detail of the exception, including a human-readable
            description of the error and a machine-readable error code used to
            identify the type of error programmatically.
        """
        detail = {
            key: value
            for key, value in vars(self).items()
            if not key.startswith('_')
        }

        detail.update({
            'error_code': self.__error_code,
            'message': self.__message,
        })

        return detail

    @property
    def error_code(self) -> T:
        """
        Return the machine-readable error code.


        :return: A machine-readable error code used to identify the type of
            error programmatically.
        """
        return self.__error_code

    @property
    def message(self) -> str:
        """
        Return the human-readable error message.


        :return: A human-readable description of the error.
        """
        return self.__message
