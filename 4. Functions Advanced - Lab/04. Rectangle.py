def rectangle(length,width):
    if not (isinstance(length,int) and isinstance(width,int)):
        return "Enter valid values!"
    def area():
        r_area=length*width
        return r_area
    def perimeter():
        r_per=2*(length+width)
        return r_per
    return f"Rectangle area: {area()}\nRectangle perimeter: {perimeter()}"


print(rectangle(2, 10))
print(rectangle('2', 10))
