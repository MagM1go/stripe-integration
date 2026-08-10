from decimal import Decimal
from typing import final

from django.db import models


@final
class DjangoItem(models.Model):
    name = models.CharField[str, str](max_length=100)
    description = models.CharField[str, str](max_length=4000)
    price = models.DecimalField[Decimal, Decimal](max_digits=10, decimal_places=2)
    currency = models.CharField[str, str](max_length=3)  # Why length = 3? See https://docs.stripe.com/api/checkout/sessions/create?api-version=2026-07-29.preview&rds=1
