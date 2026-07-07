import unittest

import last30days as cli


def _parse(*argv: str):
    parser = cli.build_parser()
    args, _extra = parser.parse_known_args(argv)
    return args


class EntertainmentCliTests(unittest.TestCase):
    def test_entertainment_default_disabled(self):
        args = _parse("선재 업고 튀어")
        self.assertFalse(args.entertainment)

    def test_entertainment_flag_enabled(self):
        args = _parse("선재 업고 튀어", "--entertainment")
        self.assertTrue(args.entertainment)


if __name__ == "__main__":
    unittest.main()
