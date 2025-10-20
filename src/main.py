from textnode import TextNode
from htmlnode import HTMLNode
def main():
    text_node = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    print(text_node)
    html_node = HTMLNode(None, None, None, {"href": "https://x.com"} )
    print(html_node)
    html_prop = html_node.props_to_html()
    print(html_prop)

main()