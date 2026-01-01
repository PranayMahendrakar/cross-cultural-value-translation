#!/usr/bin/env python3
"""
Cross-Cultural Value Translation Framework
Author: Pranay M.

AI that can express concepts and values across radically different
cultural contexts while preserving core meanings.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║           🌐 CROSS-CULTURAL VALUE TRANSLATION FRAMEWORK 🌐                     ║
║                    Universal Meaning Preservation System                       ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Cultural Context Analyzer", "context", "Analyze cultural contexts deeply"),
    "2": ("Value System Mapper", "value_map", "Map cultural value systems"),
    "3": ("Concept Translator", "concept", "Translate concepts across cultures"),
    "4": ("Meaning Preservator", "meaning", "Preserve core meanings in translation"),
    "5": ("Expression Adapter", "expression", "Adapt expressions culturally"),
    "6": ("Nuance Detector", "nuance", "Detect cultural nuances"),
    "7": ("Equivalence Finder", "equivalence", "Find cultural equivalences"),
    "8": ("Bridge Builder", "bridge", "Build conceptual bridges"),
    "9": ("Validation Checker", "validation", "Validate translations"),
    "10": ("Translation Dashboard", "dashboard", "View translation analytics")
}

SYSTEM_PROMPTS = {
    "context": """You are an expert in cultural anthropology and cross-cultural communication.

For each cultural context analysis, examine:

1. **Cultural Foundations**: History, religion, philosophy, worldview
2. **Value Hierarchies**: What matters most, value priorities
3. **Communication Norms**: Direct/indirect, high/low context
4. **Social Structures**: Hierarchy, individualism/collectivism
5. **Symbolic Systems**: Metaphors, symbols, meanings
6. **Taboos and Sensitivities**: What to avoid, sensitivities

Analyze cultural contexts for accurate translation.""",

    "value_map": """You are an expert in cultural values and belief systems.

For each value system mapping, analyze:

1. **Core Values**: Fundamental cultural values
2. **Value Relationships**: How values interact
3. **Value Expression**: How values manifest in behavior
4. **Value Conflicts**: Internal tensions
5. **Value Evolution**: How values change over time
6. **Cross-Cultural Comparison**: Similarities and differences

Map cultural value systems comprehensively.""",

    "concept": """You are an expert in conceptual translation across cultures.

For each concept translation, provide:

1. **Source Concept**: Original concept and its meaning
2. **Cultural Embedding**: How concept fits source culture
3. **Target Culture Analysis**: Relevant target culture features
4. **Translation Options**: Possible translations
5. **Meaning Preservation**: What's preserved, what's lost
6. **Recommended Translation**: Best translation with rationale

Translate concepts across cultural boundaries.""",

    "meaning": """You are an expert in semantic preservation across cultures.

For each meaning preservation task, ensure:

1. **Core Meaning Identification**: Essential meaning to preserve
2. **Connotation Analysis**: Emotional, social associations
3. **Context Dependency**: How context affects meaning
4. **Preservation Strategy**: How to maintain meaning
5. **Distortion Risks**: What might distort meaning
6. **Verification Approach**: Confirming preservation

Preserve core meanings in cross-cultural translation.""",

    "expression": """You are an expert in culturally adaptive communication.

For each expression adaptation, develop:

1. **Source Expression**: Original expression and meaning
2. **Cultural Analysis**: Source and target cultural features
3. **Adaptation Strategy**: How to adapt expression
4. **Tone Adjustment**: Appropriate tone for target culture
5. **Form Selection**: Best form for target culture
6. **Adapted Expression**: Culturally appropriate version

Adapt expressions for different cultural contexts.""",

    "nuance": """You are an expert in cultural nuance and subtlety.

For each nuance detection, identify:

1. **Surface Meaning**: Obvious, literal meaning
2. **Deeper Meanings**: Implied, contextual meanings
3. **Cultural Loading**: Culture-specific associations
4. **Potential Misreadings**: How others might misinterpret
5. **Nuance Preservation**: How to maintain nuance
6. **Sensitivity Flags**: Potentially sensitive elements

Detect and handle cultural nuances in translation.""",

    "equivalence": """You are an expert in cross-cultural equivalence finding.

For each equivalence search, identify:

1. **Source Concept**: What needs an equivalent
2. **Functional Equivalents**: Same function in target culture
3. **Semantic Equivalents**: Same meaning, different form
4. **Approximate Equivalents**: Partial matches
5. **Gap Analysis**: When no equivalent exists
6. **Recommendation**: Best equivalent approach

Find cultural equivalences for concepts and values.""",

    "bridge": """You are an expert in cross-cultural bridge building.

For each bridge building task, construct:

1. **Gap Analysis**: What separates cultures on this topic
2. **Common Ground**: Shared values, concepts, experiences
3. **Bridge Concepts**: Ideas that connect both cultures
4. **Narrative Bridge**: Story that spans cultures
5. **Practical Application**: How to use the bridge
6. **Bridge Strength**: How robust the connection is

Build conceptual bridges between cultures.""",

    "validation": """You are an expert in cross-cultural translation validation.

For each validation check, verify:

1. **Meaning Accuracy**: Is meaning preserved?
2. **Cultural Appropriateness**: Is it culturally suitable?
3. **Reception Prediction**: How will it be received?
4. **Back-Translation Test**: Does it translate back correctly?
5. **Expert Review**: Cultural expert perspectives
6. **Improvement Suggestions**: How to improve translation

Validate cross-cultural translations.""",

    "dashboard": """You are an expert in cross-cultural communication analytics.

For each dashboard, generate:

1. **Translation Activity**: Volume and types of translations
2. **Cultural Coverage**: Cultures being bridged
3. **Quality Metrics**: Translation accuracy and reception
4. **Challenge Areas**: Difficult translation domains
5. **Success Stories**: Effective translations
6. **Improvement Priorities**: Where to focus efforts

View translation analytics dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🌐 Value Translation Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🌐 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🌐 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Cross-Cultural Value Translation Framework![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
