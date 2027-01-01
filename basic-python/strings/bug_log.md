### 🐛 Bug Log: `remove()` Returning `None`

| Field | Details |
| :--- | :--- |
| **Attempted** | Used the `remove()` method. |
| **Issue** | Returned `None` instead of the expected value. |
| **Root Cause** | Python's `remove()` method modifies the list in place and always returns `None`. |
| **Fix** | Used index subscripting (`[]`) to retrieve and return the remaining value. |
