import re


def transform_to_inline_styles(html_string):
    """
    Converts HTML with <style> tag to HTML with inline styles. Intended for use with Pandas HTML tables.
    Example:
        `transform_to_inline_styles(df.style.to_html())`

    Args:
        html_string: The HTML string containing the <style> tag and table.

    Returns:
        The HTML string with inline styles.
    """
    style_match = re.search(r"<style.*?>(.*?)</style>", html_string, re.DOTALL)
    if not style_match:
        return html_string  # No style tag found, return original

    css_rules = style_match.group(1).strip().split("}")
    css_dict = {}

    for rule in css_rules:
        rule = rule.strip()
        if not rule:
            continue
        parts = rule.split("{")
        if len(parts) != 2:
            continue
        selectors = [s.strip() for s in parts[0].split(",")]
        style_declarations = parts[1].strip()

        for selector in selectors:
            css_dict[selector] = style_declarations

    html_without_style = re.sub(
        r"<style.*?>(.*?)</style>", "", html_string, flags=re.DOTALL
    ).strip()

    for selector, style_declarations in css_dict.items():
        selector = selector.replace(
            "#", ""
        )  # remove the # for the replace function to work.
        html_without_style = re.sub(
            rf'<([^>]*)id="{selector}"([^>]*)>',
            rf'<\1id="{selector}" style="{style_declarations}"\2>',
            html_without_style,
        )

    return html_without_style
