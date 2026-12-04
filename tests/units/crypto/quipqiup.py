from unittest import mock

import requests

from tests import KatanaTest

CONFIG = r"""
[manager]
flag-format=FLAG{.*?}
units=quipqiup
auto=no
"""
TARGET = b"Wkh txlfn eurzq ira mxpsv ryhu wkh odcb grj IODJ{vxevwlwxwlrq}"


def reply(data=None, status=200):
    """ Build a fake response from quipqiup """
    response = mock.Mock()
    response.json.return_value = data
    if status != 200:
        response.raise_for_status.side_effect = requests.exceptions.HTTPError(status)
    return response


class TestQuipqiup(KatanaTest):
    """ Test katana.units.crypto.quipqiup without contacting quipqiup.com """

    def run_unit(self, target):
        """ Evaluate a target that should not produce a flag or an exception """
        with mock.patch.object(self.monitor, "on_exception") as on_exception:
            self.manager.read_string(CONFIG)
            self.manager.queue_target(target)
            self.manager.start()
            self.assertTrue(self.manager.join(timeout=10), "manager timed out")
        on_exception.assert_not_called()
        self.assertEqual(self.monitor.flags, [])

    @mock.patch("katana.units.crypto.quipqiup.requests.Session.post")
    def test_polls_for_best_solution(self, post):
        wrong = {"logp": -3.1, "plaintext": "The quizm brown FLAG{wrong}"}
        right = {"logp": -1.5, "plaintext": "The quick brown FLAG{substitution}"}
        post.side_effect = [
            reply({"id": 7, "poll_interval": 0}),
            reply({"last": 0, "solutions": [wrong]}),
            reply({"last": 1, "solutions": [wrong, right]}),
        ]

        self.katana_test(
            config=CONFIG, target=TARGET, correct_flag="FLAG{substitution}"
        )

        self.assertEqual(len(self.monitor.flags), 1)
        self.assertEqual(post.call_args_list[-1][1]["json"], {"id": 7})

    @mock.patch("katana.units.crypto.quipqiup.requests.Session.post")
    def test_server_error(self, post):
        post.return_value = reply({"message": "Internal server error"}, status=500)
        self.run_unit(TARGET)
        post.assert_called_once()

    @mock.patch("katana.units.crypto.quipqiup.requests.Session.post")
    def test_skips_text_without_letters(self, post):
        self.run_unit(b"12345 678 !!")
        post.assert_not_called()
