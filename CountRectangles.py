"""
Counts the number of rectangles in a given N range.
Only count rectangles with N width and height.

Thanks to https://www.youtube.com/watch?v=YT0V8w6G3_4
"""
def count_rectangles(width:int, height:int)->int:
   vertical_lines = height+1
   horizontal_lines = width+1

   equation = (vertical_lines*height/2) * (horizontal_lines*width/2)


   return int(equation)



print(count_rectangles(1, 3) == 6)
print(count_rectangles(3, 2) == 18)
print(count_rectangles(1, 2) == 3)
print(count_rectangles(5, 4) == 150)
print(count_rectangles(11, 19) == 12540)