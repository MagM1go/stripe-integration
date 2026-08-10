from oplata.entities.item import Item
from oplata.infrastructure.models.item import DjangoItem


class ItemMapper:
    @staticmethod
    def to_django_item(item: Item) -> DjangoItem:
        return DjangoItem(
            name=item.name, 
            description=item.description, 
            price=item.price, 
            currency=item.currency
        )

    