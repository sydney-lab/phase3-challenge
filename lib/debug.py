#!/usr/bin/env python3

from author import Author
from magazine import Magazine
from article import Article

if __name__ == '__main__':
    # Create some test instances
    author1 = Author("John Doe")
    author2 = Author("Jane Smith")
    
    magazine1 = Magazine("Tech Today", "Technology")
    magazine2 = Magazine("Science Weekly", "Science")
    
    article1 = Article(author1, magazine1, "The Future of AI")
    article2 = Article(author1, magazine2, "Climate Change Solutions")
    article3 = Article(author2, magazine1, "Programming Best Practices")
    
    print("Test instances created successfully!")
    print(f"Author1 articles: {len(author1.articles())}")
    print(f"Magazine1 articles: {len(magazine1.articles())}")
    print(f"Author1 magazines: {[m.name for m in author1.magazines()]}")
    
    import code
    code.interact(local=locals())