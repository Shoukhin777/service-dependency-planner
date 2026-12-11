# service-dependency-planner

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Plan safe service startup and reverse shutdown ordering from an explicit dependency graph.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | JSON map of services and dependencies |
| Output | Deterministic startup/shutdown waves or blocked nodes |
| Limits | Does not start, stop, or contact services; cycles fail closed. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py services.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#DependencyGraph #Linux #Orchestration #Python #ServiceManagement #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
