# Magazine Domain Assessment

A Python implementation of a Magazine domain with Author, Article, and Magazine classes.

## Models
- **Author**: Has many articles, many magazines through articles
- **Magazine**: Has many articles, many authors through articles  
- **Article**: Belongs to an author and a magazine

## Setup
```bash
pipenv install
pipenv shell
```

## Testing
```bash
python lib/debug.py  # Interactive testing
pytest              # Run test suite (if available)
```

## Classes Implemented
- Author with name validation and relationship methods
- Magazine with name/category validation and aggregate methods
- Article with title validation and object relationships
- All required deliverables including bonus features