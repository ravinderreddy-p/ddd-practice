from datetime import date


def test_allocating_to_a_batch_reduces_the_available_quantity():
    from domain.batch_entity import Batch
    batch = Batch("batch-001", "SMALL-TABLE", qty=20, eta=date.today())
    from domain.order_entity import OrderLine
    line = OrderLine("order-ref", "SMALL-TABLE", 2)

    batch.allocate(line)
    assert batch.available_quantity == 18
