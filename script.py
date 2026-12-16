import re
import subprocess
import xml.etree.ElementTree as ET

UI_FILE = "untitled.ui"      # Исходный .ui файл
CLEAN_UI = "main_clean.ui"   # Временный файл без стилей
PY_FILE = "ui_main.py"       # Итоговый .py файл
QSS_FILE = "style.qss"       # Итоговый файл стилей

def scope_qss(raw_style: str, widget_class: str, widget_name: str) -> str:
    prefix = f"{widget_class}#{widget_name}" if widget_name else widget_class

    # Если внутри нет фигурных скобок — это просто набор свойств для самого виджета
    if "{" not in raw_style:
        return f"{prefix} {{\n{raw_style}\n}}"

    # Если внутри уже есть блоки селекторов, добавляем префикс родителя к каждому
    def prefix_selector(match):
        selectors_part = match.group(1).strip()
        scoped = []
        for sel in selectors_part.split(","):
            sel = sel.strip()
            if not sel:
                continue
            # Если селектор уже указывает на сам этот виджет (например, #centralwidget)
            if widget_name and sel in (f"#{widget_name}", f"{widget_class}#{widget_name}"):
                scoped.append(prefix)
            else:
                scoped.append(f"{prefix} {sel}")
        return ", ".join(scoped) + " {"

    return re.sub(r"([^{}]+)\{", prefix_selector, raw_style)

tree = ET.parse(UI_FILE)
root = tree.getroot()
qss_rules = []

for widget in root.findall(".//widget"):
    widget_class = widget.get("class")
    widget_name = widget.get("name")

    style_prop = widget.find("./property[@name='styleSheet']")
    if style_prop is not None:
        string_tag = style_prop.find("string")
        if string_tag is not None and string_tag.text:
            raw_style = string_tag.text.strip()
            if raw_style:
                qss_rules.append(scope_qss(raw_style, widget_class, widget_name))

        widget.remove(style_prop)

with open(QSS_FILE, "w", encoding="utf-8") as f:
    f.write("\n\n".join(qss_rules))

tree.write(CLEAN_UI, encoding="utf-8", xml_declaration=True)

# Если используете PyQt6 или PyQt5, замените "pyside6-uic" на "pyuic6" или "pyuic5"
subprocess.run(["pyside6-uic", CLEAN_UI, "-o", PY_FILE], check=True)

print(f"Готово! Код в {PY_FILE}, стили в {QSS_FILE}")
