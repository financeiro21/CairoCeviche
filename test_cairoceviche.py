# test_cairoceviche.py
"""
Tests for CairoCeviche module.
"""

import unittest
from cairoceviche import CairoCeviche

class TestCairoCeviche(unittest.TestCase):
    """Test cases for CairoCeviche class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CairoCeviche()
        self.assertIsInstance(instance, CairoCeviche)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CairoCeviche()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
