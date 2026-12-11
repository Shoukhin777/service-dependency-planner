# service-dependency-planner

Created and owned by Shoukhin.

Offline dependency graph planner that computes deterministic startup and shutdown waves and detects cyclic dependencies.

## Usage (Python 3.10+)

```sh
python tool.py services.json
python -m unittest -v
```

Example JSON input:

```json
{
  "database": [],
  "cache": [],
  "api": [
    "database",
    "cache"
  ],
  "frontend": [
    "api"
  ]
}
```

Dependencies must be declared graph nodes. A startup wave contains services whose dependencies were scheduled in earlier waves; shutdown waves reverse startup waves. Cycles fail closed with a list of blocked nodes (which can include downstream nodes). This planner does not start, stop or contact any service. Input names are returned and may be sensitive. Use synthetic names for public examples.

## License
MIT. See LICENSE.
