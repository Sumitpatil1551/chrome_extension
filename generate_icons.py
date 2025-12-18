import os
from PIL import Image, ImageDraw

# Create icons directory if it doesn't exist
os.makedirs('extension/icons', exist_ok=True)

def create_icon(size):
    """Create a professional stock analytics icon"""
    # Create image with gradient-like background
    img = Image.new('RGB', (size, size), color='#667eea')
    draw = ImageDraw.Draw(img)
    
    # Add a simple chart pattern
    if size >= 16:
        # Draw simple uptrend bars
        bar_width = size // 8
        bar_height = size // 3
        start_x = size // 4
        start_y = size - size // 4
        
        colors = ['#22c55e', '#3b82f6', '#f59e0b']
        for i in range(3):
            x = start_x + (i * bar_width * 1.2)
            h = bar_height * (i + 1) / 3
            # Draw bar
            draw.rectangle(
                [(x, start_y - h), (x + bar_width, start_y)],
                fill=colors[i]
            )
    
    return img

# Generate icons
sizes = [16, 48, 128]
for size in sizes:
    img = create_icon(size)
    img.save(f'extension/icons/icon{size}.png')
    print(f'✓ Generated icon{size}.png')

print('\nAll icons created successfully!')
