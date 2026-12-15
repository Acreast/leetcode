// Last updated: 12/15/2026, 11:55:41 PM
1class Solution {
2    public int[][] findFarmland(int[][] land) {
3        int rows = land.length;
4        int cols = land[0].length;
5        Set<String> visited = new HashSet<>();
6        List<int[]> result = new ArrayList<>();
7
8        for (int i = 0; i < rows; i++) {
9            for (int j = 0; j < cols; j++) {
10                if (land[i][j] == 1 && !visited.contains(i + "," + j)) {
11                    int[] bounds = dfs(land, visited, i, j);
12                    result.add(bounds);
13                }
14            }
15        }
16
17        return result.toArray(new int[result.size()][]);
18    }
19
20    private int[] dfs(int[][] land, Set<String> visited, int x, int y) {
21        Stack<int[]> stack = new Stack<>();
22        stack.push(new int[]{x, y});
23        visited.add(x + "," + y);
24
25        int minRow = x, minCol = y;
26        int maxRow = x, maxCol = y;
27
28        while (!stack.isEmpty()) {
29            int[] current = stack.pop();
30            int curX = current[0], curY = current[1];
31
32            int[][] directions = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
33            for (int[] dir : directions) {
34                int nx = curX + dir[0];
35                int ny = curY + dir[1];
36
37                if (nx >= 0 && nx < land.length && ny >= 0 && ny < land[0].length &&
38                    land[nx][ny] == 1 && !visited.contains(nx + "," + ny)) {
39                    visited.add(nx + "," + ny);
40                    stack.push(new int[]{nx, ny});
41                    minRow = Math.min(minRow, nx);
42                    minCol = Math.min(minCol, ny);
43                    maxRow = Math.max(maxRow, nx);
44                    maxCol = Math.max(maxCol, ny);
45                }
46            }
47        }
48
49        return new int[]{minRow, minCol, maxRow, maxCol};
50    }
51}