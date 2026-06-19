"""
Utilities for Python Learning App
"""

import json
import csv
from pathlib import Path
from datetime import datetime

class ProgressExporter:
    """Export learning progress to various formats"""
    
    @staticmethod
    def export_to_json(user_id, db, output_file='progress.json'):
        """Export progress to JSON"""
        progress_data = {
            'user_id': user_id,
            'exported_at': datetime.now().isoformat(),
            'progress': db.get_user_progress(user_id),
            'badges': db.get_user_badges(user_id)
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(progress_data, f, indent=2, ensure_ascii=False)
        
        return output_file
    
    @staticmethod
    def export_to_csv(user_id, db, output_file='progress.csv'):
        """Export progress to CSV"""
        progress = db.get_user_progress(user_id)
        
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Module', 'Total', 'Completed', 'Percentage'])
            
            for module, total, completed in progress:
                percentage = (completed / total * 100) if total > 0 else 0
                writer.writerow([module, total, completed, f"{percentage:.1f}%"])
        
        return output_file

class CertificateGenerator:
    """Generate completion certificates"""
    
    @staticmethod
    def generate_certificate(username, level, output_file='certificate.txt'):
        """Generate a text-based certificate"""
        certificate = f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║                    🐍 PYTHON LEARNING CERTIFICATE 🐍                      ║
║                                                                            ║
║                                                                            ║
║  This is to certify that                                                  ║
║                                                                            ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║     {username:^76}    ║
║  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ║
║                                                                            ║
║  has successfully completed the {level} level of                    ║
║  Python Programming on the Python Learning App.                           ║
║                                                                            ║
║  Date: {datetime.now().strftime('%Y-%m-%d')}                                                    ║
║                                                                            ║
║  Skills Demonstrated:                                                     ║
║  ✓ Python fundamentals and syntax                                        ║
║  ✓ Problem-solving with Python                                           ║
║  ✓ Code writing and debugging                                            ║
║  ✓ Best practices in Python programming                                  ║
║                                                                            ║
║                        🎓 Continue Learning! 🎓                            ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
        """
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(certificate)
        
        return output_file

class LearningStats:
    """Calculate and display learning statistics"""
    
    @staticmethod
    def get_stats_summary(user_id, db):
        """Get a summary of user statistics"""
        progress = db.get_user_progress(user_id)
        badges = db.get_user_badges(user_id)
        
        total_lessons = sum(total for _, total, _ in progress)
        completed_lessons = sum(completed for _, _, completed in progress)
        completion_rate = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
        
        stats = {
            'total_lessons': total_lessons,
            'completed_lessons': completed_lessons,
            'completion_rate': completion_rate,
            'badges_earned': len(badges),
            'modules_progress': progress
        }
        
        return stats
    
    @staticmethod
    def print_stats(user_id, db):
        """Print learning statistics"""
        stats = LearningStats.get_stats_summary(user_id, db)
        
        print("=" * 60)
        print("📊 LEARNING STATISTICS")
        print("=" * 60)
        print(f"Total Lessons Completed: {stats['completed_lessons']}/{stats['total_lessons']}")
        print(f"Completion Rate: {stats['completion_rate']:.1f}%")
        print(f"Badges Earned: {stats['badges_earned']}")
        print("\nProgress by Module:")
        for module, total, completed in stats['modules_progress']:
            percent = (completed / total * 100) if total > 0 else 0
            bar = "█" * int(percent / 5) + "░" * (20 - int(percent / 5))
            print(f"  {module:20} [{bar}] {completed}/{total}")
        print("=" * 60)

class CodeSnippetManager:
    """Manage saved code snippets"""
    
    def __init__(self, snippets_dir='snippets'):
        self.snippets_dir = Path(snippets_dir)
        self.snippets_dir.mkdir(exist_ok=True)
    
    def save_snippet(self, title, code, tags=None):
        """Save a code snippet"""
        filename = self.snippets_dir / f"{title.replace(' ', '_')}.py"
        
        metadata = {
            'title': title,
            'created': datetime.now().isoformat(),
            'tags': tags or []
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# {title}\n")
            f.write(f"# Tags: {', '.join(metadata['tags'])}\n")
            f.write(f"# Created: {metadata['created']}\n\n")
            f.write(code)
        
        return filename
    
    def load_snippet(self, title):
        """Load a saved code snippet"""
        filename = self.snippets_dir / f"{title.replace(' ', '_')}.py"
        
        if filename.exists():
            with open(filename, 'r', encoding='utf-8') as f:
                return f.read()
        return None
    
    def list_snippets(self):
        """List all saved snippets"""
        snippets = []
        for file in self.snippets_dir.glob('*.py'):
            snippets.append(file.stem)
        return snippets

class QuickReference:
    """Quick reference guide for Python"""
    
    REFERENCE = """
╔════════════════════════════════════════════════════════════════════════════╗
║                    PYTHON QUICK REFERENCE GUIDE                           ║
╚════════════════════════════════════════════════════════════════════════════╝

📚 DATA TYPES
───────────
int         Integer: 42, -5
float       Float: 3.14, -2.5
str         String: "hello", 'world'
bool        Boolean: True, False
list        List: [1, 2, 3], mutable
tuple       Tuple: (1, 2, 3), immutable
dict        Dict: {"key": "value"}
set         Set: {1, 2, 3}, unique values

🔧 STRING METHODS
─────────────
.upper()    Convert to uppercase
.lower()    Convert to lowercase
.strip()    Remove leading/trailing spaces
.split()    Split string into list
.join()     Join list into string
.replace()  Replace substring
.find()     Find substring position
.startswith() Check if starts with

📝 LIST METHODS
──────────────
.append()   Add element to end
.insert()   Insert at position
.remove()   Remove first occurrence
.pop()      Remove and return element
.sort()     Sort in place
.reverse()  Reverse in place
.count()    Count occurrences
.index()    Find index of element

🔄 COMMON LOOPS
──────────────
for i in range(10):
    # i: 0 to 9

for item in list:
    # Iterate through list

while condition:
    # Execute while true

❓ CONDITIONALS
───────────────
if condition:
    ...
elif other_condition:
    ...
else:
    ...

🎯 FUNCTIONS
────────────
def my_function(param1, param2):
    return result

def func_with_default(param="default"):
    ...

def func_with_args(*args, **kwargs):
    ...

🏗️ CLASSES
──────────
class MyClass:
    def __init__(self, value):
        self.value = value
    
    def method(self):
        return self.value

object = MyClass(42)
object.method()

📦 IMPORTS
──────────
import module
from module import function
from module import * (not recommended)
import module as alias

⚠️ ERROR HANDLING
─────────────────
try:
    # Code that might error
except SpecificError:
    # Handle specific error
except Exception as e:
    # Handle any error
finally:
    # Always execute

📊 COMPREHENSIONS
──────────────────
List: [x for x in range(10) if x % 2 == 0]
Dict: {k: v for k, v in items}
Set: {x for x in range(10)}

🔀 COMMON FUNCTIONS
───────────────────
len(obj)        Length
type(obj)       Type
str()           Convert to string
int()           Convert to integer
range(start, stop, step)
enumerate(list) Get index and value
zip(list1, list2)
map(func, list)
filter(func, list)
sorted(list)
sum(list)
max(list)
min(list)
print(obj)      Output
input(prompt)   User input

💫 USEFUL MODULES
──────────────────
import math     Mathematical functions
import random   Random operations
import datetime Date and time
import json     JSON parsing
import os       OS operations
import sys      System operations
import re       Regular expressions
    """
    
    @staticmethod
    def print_reference():
        """Print quick reference"""
        print(QuickReference.REFERENCE)
    
    @staticmethod
    def save_reference(filename='quick_reference.txt'):
        """Save reference to file"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(QuickReference.REFERENCE)
        return filename
