class Solution {
public:
    void dfs(int row, int col, vector<vector<int>>&land, vector<vector<bool>>&vis, vector<int>&ls){
        int n=land.size();
        int m=land[0].size();
        if(row<0 || col<0 || row>=n || col>=m || vis[row][col] || land[row][col]==0) return;
        vis[row][col]=true;
        ls[2]=max(ls[2], row);
        ls[3]=max(ls[3], col);
        dfs(row+1, col, land, vis, ls);
        dfs(row, col+1, land, vis, ls);
        dfs(row-1, col, land, vis, ls);
        dfs(row, col-1, land, vis, ls);
    }
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int n=land.size();
        int m=land[0].size();
        vector<vector<int>>ans;
        vector<vector<bool>>vis(n, vector<bool>(m, false));
        for(int i=0;i<n;i++){
            for(int j=0;j<m;j++){
                if(!vis[i][j] && land[i][j]==1){
                    vector<int>ls(4, 0);
                    ls[0]=i, ls[1]=j;
                    dfs(i, j, land, vis, ls);
                    ans.push_back(ls);
                }
            }
        }
        return ans;
    }
};