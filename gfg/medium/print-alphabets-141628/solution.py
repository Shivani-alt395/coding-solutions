def alphabets(c1: str, c2: str) -> None:
    # code here
    for i in range(ord(c1),ord(c2)+1):
        print(chr(i),end=" ")