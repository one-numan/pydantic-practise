Bahut important clarification 👇

👉 **“Pydantic me sabki list de do”** technically possible nahi hai, kyunki:

* Library bahut badi hai
* Internal + public APIs alag hote hain
* Version (v1 vs v2) me difference hota hai

Abhi hum baat kar rahe hain **Pydantic v2** ki (latest versions me yahi use hota hai).

Main tumhe **practical aur useful public API list** de raha hoon — jo real projects me kaam aati hai.

---

# 🔹 1️⃣ BaseModel (Most Important Class)

```python
from pydantic import BaseModel
```

## ✅ Important Attributes

| Attribute                | Description             |
| ------------------------ | ----------------------- |
| `model_fields`           | Model ke defined fields |
| `model_config`           | Config settings         |
| `model_computed_fields`  | Computed fields         |
| `__pydantic_validator__` | Internal validator      |

---

## ✅ Important Methods (Use in Real Projects)

| Method                      | Purpose                               |
| --------------------------- | ------------------------------------- |
| `model_dump()`              | Dict me convert                       |
| `model_dump_json()`         | JSON me convert                       |
| `model_validate(data)`      | Data validate karna                   |
| `model_validate_json(json)` | JSON validate                         |
| `model_copy()`              | Copy banana                           |
| `model_rebuild()`           | Model rebuild                         |
| `model_json_schema()`       | JSON schema generate                  |
| `model_construct()`         | Validation bypass karke object banana |

---

# 🔹 2️⃣ Field Related

```python
from pydantic import Field
```

| Feature          | Example                          |
| ---------------- | -------------------------------- |
| Default value    | `name: str = "Rahul"`            |
| Description      | `Field(description="User name")` |
| Validation rules | `Field(min_length=3)`            |
| Alias            | `Field(alias="userName")`        |
| Default factory  | `Field(default_factory=list)`    |

---

# 🔹 3️⃣ Validators

```python
from pydantic import field_validator
```

| Type               | Purpose                 |
| ------------------ | ----------------------- |
| `@field_validator` | Specific field validate |
| `@model_validator` | Full model validate     |

---

# 🔹 4️⃣ Config (v2 Style)

```python
from pydantic import ConfigDict
```

Common options:

| Option                  | Meaning            |
| ----------------------- | ------------------ |
| `extra="allow"`         | Extra fields allow |
| `extra="ignore"`        | Ignore extra       |
| `extra="forbid"`        | Error on extra     |
| `frozen=True`           | Immutable model    |
| `populate_by_name=True` | Alias support      |

---

# 🔹 5️⃣ Special Types

Pydantic me built-in types bhi milte hain:

| Type          | Use                 |
| ------------- | ------------------- |
| `EmailStr`    | Email validation    |
| `AnyUrl`      | URL validation      |
| `HttpUrl`     | HTTP URL            |
| `UUID4`       | UUID validation     |
| `SecretStr`   | Hidden string       |
| `PositiveInt` | > 0 integer         |
| `conint()`    | Custom int rules    |
| `constr()`    | Custom string rules |
| `confloat()`  | Float constraints   |

---

# 🔹 6️⃣ Parsing / Validation Utilities

| Function        | Purpose                      |
| --------------- | ---------------------------- |
| `TypeAdapter`   | Standalone validation        |
| `validate_call` | Function argument validation |

---

# 🔹 7️⃣ Dataclasses Support

```python
from pydantic.dataclasses import dataclass
```

Pydantic dataclass support bhi deta hai.

---

# 🔹 8️⃣ Errors

| Class               | Purpose               |
| ------------------- | --------------------- |
| `ValidationError`   | Validation fail error |
| `PydanticUserError` | Usage error           |

---

# 🔹 9️⃣ RootModel (Advanced)

```python
from pydantic import RootModel
```

Single root value models ke liye.

---

# 🔥 Most Commonly Used in Real Life

90% projects me sirf ye use hota hai:

* `BaseModel`
* `Field`
* `field_validator`
* `ConfigDict`
* `ValidationError`
* `EmailStr`
* `model_dump()`
* `model_validate()`

---

# 🎯 Important

Agar tum complete raw internal list dekhna chahte ho, tum run kar sakte ho:

```python
import pydantic
print(dir(pydantic))
```

Ya:

```python
help(pydantic)
```

---

# 📌 Final Reality Check

Pydantic ek huge validation engine hai.
Sab yaad karne ki zarurat nahi hoti.

Best approach:

1. BaseModel master karo
2. Field constraints samjho
3. Validators samjho
4. Config options samjho

Bas — tum production ready ho jaoge.

---

