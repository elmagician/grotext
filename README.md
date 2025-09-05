# Grotext

Grotext is a context management library motivated by the golang native `context` management witch feels missing for
a while.

It provides a simple class inheriting  dictionaries with set methods to add and retrieve keys from context. 
Though based on `dict` using context builder ensure that new context does not conflict with previous one.

```python
ctx = Context().with_values("test", 123) # has only test as context
ctx2 = ctx.with_values("woo", True) # ctx2 has both test & woo while ctx still has only test
```


