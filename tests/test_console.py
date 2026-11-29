#!/usr/bin/python3
"""Unit tests for the console module and do_create parameters."""
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage


class TestConsoleCreate(unittest.TestCase):
    """Tests for the create command with parameters."""

    def setUp(self):
        """Reset file storage before each test."""
        if os.getenv('HBNB_TYPE_STORAGE') != 'db':
            if os.path.exists("file.json"):
                os.remove("file.json")
            storage._FileStorage__objects.clear()

    def tearDown(self):
        """Clean up file.json and memory after each test."""
        if os.getenv('HBNB_TYPE_STORAGE') != 'db':
            if os.path.exists("file.json"):
                os.remove("file.json")
            storage._FileStorage__objects.clear()

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "FileStorage only")
    def test_create_state_with_string(self):
        """Test creating a State with a string parameter."""
        with patch('sys.stdout', new=StringIO()) as f:
            HBNBCommand().onecmd('create State name="California"')
            state_id = f.getvalue().strip()

        key = "State.{}".format(state_id)
        self.assertIn(key, storage.all())
        self.assertEqual(storage.all()[key].name, "California")

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "FileStorage only")
    def test_create_string_underscores_and_quotes(self):
        """Test underscore replacement and escaped quotes in strings."""
        cmd = 'create State name="My_\"little\"_house"'
        with patch('sys.stdout', new=StringIO()) as f:
            HBNBCommand().onecmd(cmd)
            state_id = f.getvalue().strip()

        key = "State.{}".format(state_id)
        self.assertEqual(storage.all()[key].name, 'My "little" house')

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "FileStorage only")
    def test_create_place_with_int_and_float(self):
        """Test creating a Place with string, integer, and float params."""
        cmd = ('create Place city_id="0001" user_id="0001" '
               'name="My_little_house" number_rooms=4 number_bathrooms=2 '
               'max_guest=10 price_by_night=300 latitude=37.773972 '
               'longitude=-122.431297 invalid_param')
        with patch('sys.stdout', new=StringIO()) as f:
            HBNBCommand().onecmd(cmd)
            place_id = f.getvalue().strip()

        key = "Place.{}".format(place_id)
        obj = storage.all()[key]
        self.assertEqual(obj.name, "My little house")
        self.assertEqual(obj.number_rooms, 4)
        self.assertIsInstance(obj.number_rooms, int)
        self.assertEqual(obj.latitude, 37.773972)
        self.assertIsInstance(obj.latitude, float)
        self.assertFalse(hasattr(obj, "invalid_param"))

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "FileStorage only")
    def test_create_state_regular(self):
        """Test creating a State without parameters."""
        with patch('sys.stdout', new=StringIO()) as f:
            HBNBCommand().onecmd('create State')
            state_id = f.getvalue().strip()
        self.assertIn("State.{}".format(state_id), storage.all())


if __name__ == "__main__":
    unittest.main()
