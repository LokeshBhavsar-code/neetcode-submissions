class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n=len(heights)
        stack=[]
        max_area=0

        for i ,height in enumerate(heights):
            start=i
            while stack and stack[-1][0]>height:
                
                h,j=stack.pop()
                w=i-j
                a=h*w
                max_area=max(a,max_area)
                start=j
            stack.append((height,start))
                

        while stack:
            h,j=stack.pop()
            w=n-j
            max_area=max(max_area,h*w)
        return max_area