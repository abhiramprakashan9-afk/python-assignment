from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Item
import threading
from django.db import connection


@receiver(post_save, sender=Item)
def item_saved(sender, instance, **kwargs):
    print("Signal receiver executed")

@receiver(post_save, sender=Item)
def item_saved(sender, instance, **kwargs):
    print("Receiver thread:", threading.get_ident())

@receiver(post_save, sender=Item)
def item_saved(sender, instance, **kwargs):
    print("Inside transaction:", connection.in_atomic_block)