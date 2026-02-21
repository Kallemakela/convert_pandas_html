# convert_pandas_html

Preserve pandas styling like colors when exporting to HTML. Works with LaTeX tables.

## Usage

`from convert_pandas_html import transform_to_inline_styles`

```python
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
    ...
```
