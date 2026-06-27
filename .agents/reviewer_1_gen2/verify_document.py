import re
import os

doc_path = r"c:\Users\henry\Desktop\Accountability Agent!!!!!\docs\extreme_behavioral_methods.md"

if not os.path.exists(doc_path):
    print(f"Error: {doc_path} does not exist")
    exit(1)

with open(doc_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Verify 30 unique methods
methods = re.findall(r"^### Method (\d+):\s*(.*)", content, re.MULTILINE)
print(f"Found {len(methods)} methods:")
for idx, title in methods:
    print(f"  Method {idx}: {title}")

# Check uniqueness of numbers and titles
numbers = [int(m[0]) for m in methods]
titles = [m[1].strip() for m in methods]

unique_numbers = set(numbers)
unique_titles = set(titles)

print(f"Unique method count: {len(unique_titles)}")
if len(methods) != 30:
    print(f"FAIL: Expected 30 methods, found {len(methods)}")
else:
    print("PASS: Exactly 30 methods found.")

if len(unique_numbers) != 30:
    print(f"FAIL: Not all method numbers are unique: {numbers}")
else:
    print("PASS: All method numbers are unique.")

if len(unique_titles) != 30:
    print(f"FAIL: Duplicate titles found: {titles}")
else:
    print("PASS: All titles are unique.")

# Verify Method 10 and 30 names
m10_title = [t for n, t in methods if int(n) == 10][0]
m30_title = [t for n, t in methods if int(n) == 30][0]
print(f"Method 10 title: {m10_title}")
print(f"Method 30 title: {m30_title}")
if "App Bricking" in m30_title:
    print("PASS: Method 30 is the App Bricking Illusion.")
else:
    print("FAIL: Method 30 is not the App Bricking Illusion.")

if m10_title != m30_title:
    print("PASS: Method 10 and Method 30 are distinct.")
else:
    print("FAIL: Method 10 and Method 30 are duplicates.")

# 2. Verify Method 12 contains Academic References
# Let's extract Method 12 content
m12_match = re.search(r"(### Method 12: Triad SMS Escapes.*?)### Method 13:", content, re.DOTALL)
if m12_match:
    m12_content = m12_match.group(1)
    if "Academic References & Precedents" in m12_content:
        print("PASS: Method 12 contains Academic References & Precedents.")
        # Print references
        refs = re.findall(r"\*\s+\*\*Academic References & Precedents\*\*:(.*?)\*", m12_content, re.DOTALL)
        if refs:
            print(f"References found: {refs[0].strip()}")
        else:
            print("References block found but sub-extraction differed.")
    else:
        print("FAIL: Method 12 does not contain Academic References & Precedents.")
else:
    print("FAIL: Could not locate Method 12 block.")

# 3. Verify Method 29 specifies Device Owner and startLockTask
m29_match = re.search(r"(### Method 29: Kiosk Mode Lockout.*?)### Method 30:", content, re.DOTALL)
if m29_match:
    m29_content = m29_match.group(1)
    if "Device Owner" in m29_content and "startLockTask" in m29_content:
        print("PASS: Method 29 specifies Device Owner and startLockTask.")
    else:
        print("FAIL: Method 29 is missing Device Owner or startLockTask specification.")
else:
    print("FAIL: Could not locate Method 29 block.")

# 4. Verify iOS sandboxing limitations
if "iOS Sandboxing Limitations & Technical Constraints" in content:
    print("PASS: iOS Sandboxing Limitations section found.")
else:
    print("FAIL: iOS Sandboxing Limitations section missing.")

# 5. Verify Challenger Mitigations (Safe Mode, Offline count, Audio redirection loopback, ADB block, dynamic reflection prompts)
mitigations_present = True
required_terms = [
    "Challenger Mitigations & Bypass Countermeasures",
    "Safe Mode",
    "Offline",
    "loopback",
    "ADB",
    "reflection"
]
for term in required_terms:
    if term in content:
        print(f"PASS: Mitigations contain term '{term}'.")
    else:
        print(f"FAIL: Mitigations missing term '{term}'.")
        mitigations_present = False

# 6. Check for placeholders or obvious indicators of WIP
placeholders = re.findall(r"\[TODO\]|TODO|\[TBD\]|TBD|\[Insert.*?\]|<insert.*?>", content, re.IGNORECASE)
if placeholders:
    print(f"FAIL: Found placeholders: {placeholders}")
else:
    print("PASS: No placeholders found.")

# Verify formatting (asymmetric asterisks, etc.)
# Check for lines like *Text** or **Text*
asymmetric_asterisks = re.findall(r"(?<!\*)\*[^* \n][^*\n]*\*\*(?!\*)|(?<!\*)\*\*[^* \n][^*\n]*\*(?!\*)", content)
if asymmetric_asterisks:
    print(f"FAIL: Found asymmetric asterisks: {asymmetric_asterisks}")
else:
    print("PASS: No asymmetric asterisks found.")
