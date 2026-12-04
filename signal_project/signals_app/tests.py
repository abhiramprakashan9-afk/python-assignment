from django.test import TestCase
from .models import Item
import threading
from django.db import transaction

class SignalTest(TestCase):
    
    def test_sync(self):
        print("Before saving")
        Item.objects.create(name="Book")
        print("After saving")

    def test_same_thread(self):
        caller_thread = threading.get_ident()
        Item.objects.create(name="Book")
        print("Caller thread:", caller_thread)

    def test_same_transaction(self):
        with transaction.atomic():
            Item.objects.create(name="Book")

