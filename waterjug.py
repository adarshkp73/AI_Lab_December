class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target > x + y:
            return False

        stack = [(0, 0)]
        visited = set()

        while stack:
            a, b = stack.pop()

            if a + b == target:
                return True

            if (a, b) in visited:
                continue
            visited.add((a, b))

            # Fill either jug, or empty either jug
            stack.extend([
                (x, b),  # Fill jug X
                (a, y),  # Fill jug Y
                (0, b),  # Empty jug X
                (a, 0)   # Empty jug Y
            ])

            # Pour water from X into Y
            pour_x_to_y = min(a, y - b)
            stack.append((a - pour_x_to_y, b + pour_x_to_y))

            # Pour water from Y into X
            pour_y_to_x = min(b, x - a)
            stack.append((a + pour_y_to_x, b - pour_y_to_x))

        return False

# --- Driver Code to Test ---
if __name__ == "__main__":
    sol = Solution()
    print(sol.canMeasureWater(3, 5, 4))  # Output: True
    print(sol.canMeasureWater(2, 6, 5))  # Output: False
    print(sol.canMeasureWater(1, 2, 3))  # Output: True
