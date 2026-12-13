import argparse
import json
from pathlib import Path

def estimate(text):
    """Rough character-based estimate, not a model tokenizer."""
    return (len(text)+3)//4

def render(template, values):
    return template.format_map(values)

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Offline prompt utilities")
    s=p.add_subparsers(dest="command",required=True)
    e=s.add_parser("estimate"); e.add_argument("text")
    r=s.add_parser("render"); r.add_argument("template",type=Path); r.add_argument("values",type=Path)
    a=p.parse_args()
    if a.command=="estimate": print(estimate(a.text))
    else: print(render(a.template.read_text(),json.loads(a.values.read_text())))
