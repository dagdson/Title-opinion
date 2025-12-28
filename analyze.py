import re

with open('index.html', 'r') as f:
    content = f.read()

# Find all switchView calls
switch_view_calls = re.findall(r"switchView\('([^']+)'\)", content)
unique_calls = sorted(list(set(switch_view_calls)))

# Find all view IDs
view_ids = re.findall(r'id="view-([^"]+)"', content)
unique_view_ids = sorted(list(set(view_ids)))

print("Unique switchView calls:", unique_calls)
print("Unique view IDs:", unique_view_ids)

missing_views = [call for call in unique_calls if call not in unique_view_ids]
print("Missing views:", missing_views)

orphaned_views = [view for view in unique_view_ids if view not in unique_calls]
print("Orphaned views:", orphaned_views)
