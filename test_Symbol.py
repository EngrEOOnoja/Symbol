from unittest import TestCase

from return_true import is_balanced


class Test(TestCase):
    def test_is_balanced(self):
        list = "{(<>))[]"
        result = is_balanced(list)
        self.assertEqual(result, True)
    def test_list2(self):
        list = "{(<>))]"
        result = is_balanced(list)
        self.assertEqual(result, False)
