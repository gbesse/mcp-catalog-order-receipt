# mcp-catalog-order-receipt

## Français

Vérifier la stabilité de l’ordre des outils entre répliques.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m mcp_catalog_order_receipt examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Sépare l’ajout ou le retrait d’outils du réordonnancement de ceux conservés.

### Limites

Comparaison locale sur relevés fournis, sans requête réseau ni validation de compatibilité complète.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Check tool order stability between replicas.

Synthetic data; no network access or secret required.

```sh
python -m mcp_catalog_order_receipt examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Separates added or removed tools from reordering among retained tools.

### Limits

Local comparison on supplied observations, with no network calls or full compatibility validation.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Comprobar el orden estable de herramientas entre réplicas.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m mcp_catalog_order_receipt examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Distingue herramientas añadidas o retiradas del cambio de orden de las conservadas.

### Límites

Comparación local con observaciones proporcionadas, sin llamadas de red ni validación completa de compatibilidad.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/blog/content/posts/2026-07-28-spec-ga/index.md
