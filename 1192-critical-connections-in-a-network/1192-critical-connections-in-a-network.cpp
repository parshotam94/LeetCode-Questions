class Solution {
public:
    vector<vector<int>>bridges;
    int timer=1;
    void dfs(int node, int parent, vector<bool>&vis, vector<int>adj[], vector<int>&tin, vector<int>&low){
        vis[node]=true;
        tin[node]=low[node]=timer;
        timer++;
        for(auto it: adj[node]){
            if(it==parent) continue;
            if(!vis[it]){
                dfs(it, node, vis, adj, tin, low);
                low[node]=min(low[it], low[node]);
                if(low[it]>tin[node]){
                    bridges.push_back({it, node});
                }
            }
            else{
                low[node]=min(low[node], low[it]);
            }
        }
    }
    vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
        vector<int>adj[n];
        for(auto it: connections){
            adj[it[0]].push_back(it[1]);
            adj[it[1]].push_back(it[0]);
        }
        vector<bool>vis(n, false);
        vector<int>tin(n);
        vector<int>low(n);
        dfs(0, -1, vis, adj, tin, low);
        return bridges;
    }
};