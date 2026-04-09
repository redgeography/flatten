def flatten(agg):
  if not (isinstance(agg, tuple) or isinstance(agg, list)):
    agg = tuple(agg)
  
  remaining = [agg]
  result = []
  type_class = list if isinstance(agg, list) else tuple
  while remaining:
    for x in remaining[0]:
      if isinstance(x, type_class):
        remaining.append(x)
      elif x is agg:
        raise RecursionError("cannot flatten an infinite " + getattr(type_class, "__name__", ""))
      else:
        result.append(x)
    del remaining[0]
  return tuple(result) if type_class is tuple else result
