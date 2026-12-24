import unittest

from streamlit.testing.v1 import AppTest


class MuseumTest(unittest.TestCase):
    def test_pages_and_missing_metals(self):
        app = AppTest.from_file("main.py", default_timeout=30).run()
        self.assertFalse(app.exception)
        self.assertIn("Unknown", app.sidebar.multiselect[0].options)

        app.sidebar.radio[0].set_value("Data").run()
        self.assertFalse(app.exception)
        coins = app.dataframe[0].value
        self.assertFalse(coins.isna().any().any())

        app.sidebar.multiselect[0].set_value([]).run()
        self.assertFalse(app.exception)
        self.assertTrue(app.dataframe[0].value.empty)

        app.sidebar.multiselect[0].set_value(["Unknown"]).run()
        self.assertFalse(app.exception)
        metals = app.dataframe[0].value["Metal"]
        self.assertGreater(len(metals), 0)
        self.assertTrue(metals.eq("Unknown").all())

        app.sidebar.multiselect[0].set_value(["All"])
        app.sidebar.radio[0].set_value("Visualizations").run()
        self.assertFalse(app.exception)
        app.sidebar.multiselect[0].set_value(["Unknown"])
        app.sidebar.radio[0].set_value("Coin Catalog").run()
        self.assertFalse(app.exception)
