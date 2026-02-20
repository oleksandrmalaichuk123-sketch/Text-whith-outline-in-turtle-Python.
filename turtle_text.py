def fill_text(tur, text : str, n : int = 1, x : float = 0, y : float = 0, coef : float = 5 / 6, fill_c : str = "gray", out_c : str = "black", ft : tuple = ("Impact", 20, "italic")) -> None:
    tur.color(out_c)
    for i in range(-n, n + 1):
        tur.up()
        tur.goto(x - n , y + i * coef)
        tur.down()
        tur.write(f"{text}  ", font=ft)

    for i in range(-n, n + 1):
        tur.up()
        tur.goto(x + n , y + i * coef)
        tur.down()
        tur.write(f"{text}  ", font=ft)

    for i in range(-n, n + 1):
        tur.up()
        tur.goto(x + i , y - n * coef)
        tur.down()
        tur.write(f"{text}  ", font=ft)

    for i in range(-n, n + 1):
        tur.up()
        tur.goto(x - i , y - n * coef)
        tur.down()
        tur.write(f"{text}  ", font=ft)
    tur.up()
    tur.goto(x, y)
    tur.down()
    tur.color(fill_c)
    tur.write(f"{text}  ", font=ft) 
