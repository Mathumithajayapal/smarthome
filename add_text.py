import os
import re

directory = '.'

for filename in os.listdir(directory):
    if not filename.endswith('.html'):
        continue
    filepath = os.path.join(directory, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # 1. Update Logo in the header to include the text next to it
    # We only update the one in the header, which is inside <a href="index.html" class="flex items-center gap-3">
    # We replaced it with: <img src="images/smarthome_logo.png" alt="SmartHome Care Logo" class="h-10 object-contain">
    
    # We want to change:
    # <img src="images/smarthome_logo.png" alt="SmartHome Care Logo" class="h-10 object-contain">
    # To:
    # <img src="images/smarthome_logo.png" alt="SmartHome Care Logo" class="h-10 object-contain">
    # <div class="flex flex-col hidden sm:flex">
    #   <span class="text-2xl font-semibold tracking-tight text-brand-dark dark:text-brand-light uppercase">SmartHome<span class="text-accent"> Care</span></span>
    # </div>
    # But ONLY in the header, not in login/register containers.
    # The header one is usually preceded by `<a href="index.html" class="flex items-center gap-3">\n            <img...`
    
    pattern = re.compile(
        r'(<a href="index\.html" class="flex items-center gap-3">\s*)'
        r'(<img src="images/smarthome_logo\.png" alt="SmartHome Care Logo" class="h-10 object-contain">)'
    )
    
    replacement = (
        r'\1\2\n'
        r'            <div class="flex flex-col hidden sm:flex">\n'
        r'              <span class="text-2xl font-semibold tracking-tight text-brand-dark dark:text-brand-light uppercase">SmartHome<span class="text-accent"> Care</span></span>\n'
        r'            </div>'
    )
    
    content = pattern.sub(replacement, content)

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")

print("Done")
