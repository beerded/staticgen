from textnode import TextNode, TextType

def main():
    a = TextNode("This is some plain text.", TextType.TEXT)
    b = TextNode("This is some achor text", TextType.LINK, "https://www.boot.dev")
    print(a)
    print(b)

if __name__ == "__main__":
    main()
