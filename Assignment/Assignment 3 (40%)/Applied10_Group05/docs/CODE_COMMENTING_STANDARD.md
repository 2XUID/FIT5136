# MSSRB Code Commenting Standard

This project uses comments and docstrings to make the Python terminal
implementation readable for FIT5136 markers, tutors, teammates, and future
maintainers without changing behaviour.

## Module Docstrings

Each important module should start with a concise docstring that explains:

- the module's responsibility,
- where it fits in the boundary, controller, entity, repository, service,
  validator, or utility architecture,
- any important MSSRB requirement constraint reflected in the file.

Example:

```python
"""Manage internal MSSRB student funds and transaction history.

Funds are an internal ledger only. This service updates student balances in CSV
storage and records transaction evidence, but it does not call external payment
gateways or handle bank/card details.
"""
```

## Class Docstrings

Major classes should explain the domain concept or layer responsibility. Entity
classes describe the business object, service classes describe rules and side
effects, repositories describe CSV persistence, and boundary classes describe
terminal input/output responsibility.

## Method and Function Docstrings

Public methods and important helper functions should explain what the method
does and, where relevant, its side effects. Mention CSV writes, balance changes,
package-hour changes, deposit holds/refunds, strike creation, or ban activation
when those effects occur.

## Block Comments

Use block comments for non-obvious business decisions, such as:

- availability is calculated from opening hours and bookings,
- room prices are fixed by room type,
- package hours apply only to small rooms,
- checkout review must not mutate bookings, balances, packages, promos, or
  deposits,
- confirmation repeats availability validation before writing records,
- no-show and late-cancellation strikes share the same three-strike ban rule,
- confirm-show correction rolls back the linked no-show strike/ban while keeping
  financial audit rows.

## Inline Comments

Inline comments should explain why a line exists, not what Python syntax does.
Prefer a short comment before a block when the explanation applies to multiple
lines.

## Comments to Avoid

Avoid comments that restate obvious code, use vague language, or imply features
outside scope.

Do not write comments such as:

```python
# Import csv.
# Loop through bookings.
# Return the result.
# Check if true.
```

Do not mention unsupported roles such as customer, staff, or super admin as
available features. Do not imply external payment, password reset/change,
manual availability status, admin price editing, or equipment inventory
quantity management exists.

## Project-Specific Examples

```python
# Room prices are fixed by room type and are not editable by admin users.
ROOM_TYPE_PRICES = {
    RoomType.SMALL: Decimal("10.00"),
    RoomType.MEDIUM: Decimal("40.00"),
    RoomType.LARGE: Decimal("80.00"),
}
```

```python
# The final availability check protects against another booking being confirmed
# after the student first viewed the review screen.
quote = self.prepare_checkout(...)
```

```python
def validate_top_up(amount: Decimal) -> None:
    """Validate that a single top-up is greater than AUD 0 and no more than AUD 1000."""
```
