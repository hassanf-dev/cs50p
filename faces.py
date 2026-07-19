def main():
   x = input()
   y = convert(x)
   print(y)


def convert(faces):
    faces = faces.replace(':)', '🙂')
    faces = faces.replace(':(', '🙁')
    return faces

main()