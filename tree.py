import argparse    
import os           
from colored import Fore, Style  
from PIL import Image, ImageDraw  


def build_tree_lines(path, prefix="", depth=0, max_depth=None):
    color_lines = []                     
    plain_lines = []                       

    if max_depth is not None and depth >= max_depth:  
        return color_lines, plain_lines

    try:
        items = sorted(os.listdir(path))   
    except PermissionError:                
        msg = f"{prefix}[Permission denied]"
        color_lines.append(f"{Fore.red}{msg}{Style.reset}")
        plain_lines.append(msg)
        return color_lines, plain_lines

    total = len(items)                     

    for idx, name in enumerate(items):     
        is_last = (idx == total - 1)       
        conn = "└── " if is_last else "├── "  
        full_path = os.path.join(path, name)  

        if os.path.isdir(full_path):       
            label = f"{name}/"             
            color = Fore.cyan              
        else:                              
            label = name                   
            color = Fore.green             

        plain_line = f"{prefix}{conn}{label}"  
        color_line = f"{prefix}{conn}{color}{label}{Style.reset}"  

        color_lines.append(color_line)     
        plain_lines.append(plain_line)     

        if os.path.isdir(full_path):      
            pad = "    " if is_last else "│   "  
            sub_color, sub_plain = build_tree_lines(  
                full_path,
                prefix=prefix + pad,
                depth=depth + 1,
                max_depth=max_depth,
            )
            color_lines.extend(sub_color)  
            plain_lines.extend(sub_plain)  

    return color_lines, plain_lines        


def save_tree_img(title, plain_lines, out_file):
    all_lines = [title] + plain_lines      
    line_h = 22                            
    pad_x = 20                             
    pad_y = 20                             

    max_len = max((len(line) for line in all_lines), default=10)  
    img_w = max(400, pad_x * 2 + max_len * 8)  
    img_h = max(120, pad_y * 2 + len(all_lines) * line_h)  

    img = Image.new("RGB", (img_w, img_h), color=(30, 30, 30))  
    draw = ImageDraw.Draw(img)             

    full_text = "\n".join(all_lines)       
    draw.multiline_text(                   
        (pad_x, pad_y),
        full_text,
        fill=(230, 230, 230),              
        spacing=6,                         
    )

    img.save(out_file)                     


def main():
    parser = argparse.ArgumentParser(      
        description="Directory tree generator in Python."
    )
    parser.add_argument(                   
        "path",
        nargs="?",                         
        default=".",
        help="Root directory path (default: current directory).",
    )
    parser.add_argument(                   
        "-d", "--depth",
        type=int,                          
        default=None,                      
        help="Maximum tree depth (e.g. 3).",
    )
    parser.add_argument(                   
        "-o", "--output",
        type=str,
        default=None,
        help="Save tree as an image (e.g. tree.png).",
    )

    args = parser.parse_args()             

    if not os.path.exists(args.path):      
        print(f"{Fore.red}Error: path '{args.path}' does not exist.{Style.reset}")
        return

    root_dir = os.path.abspath(args.path)  
    print(f"{Fore.blue}{Style.bold}{root_dir}{Style.reset}")  

    color_lines, plain_lines = build_tree_lines(  
        root_dir,
        max_depth=args.depth,
    )

    for line in color_lines:               
        print(line)

    if args.output:                        
        save_tree_img(root_dir, plain_lines, args.output)
        print(f"\n{Fore.yellow}Image saved to: {args.output}{Style.reset}")


if __name__ == "__main__":                  
    main()
