import os

title = "Vietnamese Coffee Milk Donuts, makes 12."
tangzhong_dough = (
    "Tangzhong: 25g bread flour + 125ml milk. Dough: 475g bread flour, "
    "55g sugar, 7g instant yeast, 8g salt, 120ml milk at 38°C, "
    "2 eggs (100g), 60g soft butter."
)
glaze = (
    "Glaze: 160g icing sugar, 60g condensed milk, 30ml strong black "
    "coffee, pinch of salt; 1 tsp crushed roasted coffee beans."
)
step1 = "1. Whisk tangzhong over medium heat to 65°C, thick like custard; cool to 38°C."
step2 = (
    "2. Mix tangzhong, flour, sugar, yeast, salt, milk, eggs to a shaggy "
    "dough; rest 10 min; knead in butter 8-10 min until smooth, a pinch "
    "stretching translucent."
)
step3 = (
    "3. Rise covered 60-75 min at 24-26°C until doubled; roll 1.5cm thick; "
    "cut twelve 8cm rings with 3cm holes; proof on floured parchment "
    "30-40 min until puffy, a dent springing back slowly."
)
step4 = (
    "4. Heat 5cm neutral oil to 175°C; fry 3-4 at a time, 60-75 sec per "
    "side to deep golden, holding 170-180°C; drain on a rack 2 min."
)
step5 = (
    "5. Whisk glaze pourable; dip warm tops, scatter coffee beans; set "
    "10 min; pillowy inside, bitter-sweet on top; eat same day."
)

entry = "\n".join(
    [title, tangzhong_dough, glaze, step1, step2, step3, step4, step5]
)


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
