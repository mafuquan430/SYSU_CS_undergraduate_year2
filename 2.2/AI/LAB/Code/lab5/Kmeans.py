# c:\Users\86157\Desktop\AI\LAB\Code\lab5\kmeans_clustering.py

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
import time

class KMeans:
    def __init__(self, k=3, max_iters=100, distance_metric='euclidean'):
        """
        初始化KMeans聚类器
        
        参数:
            k: 聚类数量
            max_iters: 最大迭代次数
            distance_metric: 距离度量方式，可选'euclidean'(欧氏距离)或'manhattan'(曼哈顿距离)
        """
        self.k = k
        self.max_iters = max_iters
        self.distance_metric = distance_metric
        self.centroids = None
        self.labels = None
        
    def calculate_distance(self, X, centroids):
        """
        计算每个样本点到每个聚类中心的距离
        
        参数:
            X: 样本数据，形状为(n_samples, n_features)
            centroids: 聚类中心，形状为(k, n_features)
            
        返回:
            distances: 每个样本到每个聚类中心的距离，形状为(n_samples, k)
        """
        n_samples = X.shape[0]
        distances = np.zeros((n_samples, self.k))
        
        for i in range(self.k):
            if self.distance_metric == 'euclidean':
                # 欧氏距离: sqrt(sum((x - y)^2))
                distances[:, i] = np.sqrt(np.sum((X - centroids[i])**2, axis=1))
            elif self.distance_metric == 'manhattan':
                # 曼哈顿距离: sum(|x - y|)
                distances[:, i] = np.sum(np.abs(X - centroids[i]), axis=1)
            else:
                raise ValueError("不支持的距离度量方式")
                
        return distances
    
    def fit(self, X):
        """
        使用K-means算法对数据进行聚类
        
        参数:
            X: 样本数据，形状为(n_samples, n_features)
            
        返回:
            self: 返回自身实例
        """
        n_samples, n_features = X.shape
        
        # 随机初始化聚类中心
        random_indices = np.random.choice(n_samples, self.k, replace=False)
        self.centroids = X[random_indices]
        
        for _ in range(self.max_iters):
            # 计算每个样本到每个中心的距离
            distances = self.calculate_distance(X, self.centroids)
            
            # 将每个样本分配给最近的聚类中心
            new_labels = np.argmin(distances, axis=1)
            
            # 如果聚类结果没有变化，提前结束迭代
            if hasattr(self, 'labels') and np.all(self.labels == new_labels):
                break
                
            self.labels = new_labels
            
            # 更新聚类中心
            for i in range(self.k):
                cluster_points = X[self.labels == i]
                if len(cluster_points) > 0:
                    self.centroids[i] = np.mean(cluster_points, axis=0)
        
        return self
    
    def predict(self, X):
        """
        预测新数据的聚类标签
        
        参数:
            X: 样本数据，形状为(n_samples, n_features)
            
        返回:
            labels: 每个样本的聚类标签
        """
        distances = self.calculate_distance(X, self.centroids)
        return np.argmin(distances, axis=1)


def evaluate_kmeans(data, k_values, distance_metrics, n_init=5):
    """
    评估不同k值和距离度量方法的聚类效果
    
    参数:
        data: 数据集
        k_values: 待评估的k值列表
        distance_metrics: 待评估的距离度量方法
        n_init: 每个配置运行的次数
        
    返回:
        best_params: 最佳参数组合
        best_score: 最佳轮廓系数
    """
    best_score = -1
    best_params = None
    
    results = []
    
    for k in k_values:
        for metric in distance_metrics:
            scores = []
            times = []
            
            for _ in range(n_init):
                start_time = time.time()
                kmeans = KMeans(k=k, distance_metric=metric)
                kmeans.fit(data)
                end_time = time.time()
                
                # 计算轮廓系数，评估聚类效果
                if len(np.unique(kmeans.labels)) > 1:  # 确保至少有两个聚类
                    score = silhouette_score(data, kmeans.labels)
                    scores.append(score)
                    times.append(end_time - start_time)
            
            if scores:
                avg_score = np.mean(scores)
                avg_time = np.mean(times)
                results.append({
                    'k': k,
                    'metric': metric,
                    'silhouette_score': avg_score,
                    'time': avg_time
                })
                
                print(f"k={k}, metric={metric}, 轮廓系数={avg_score:.4f}, 平均运行时间={avg_time:.4f}秒")
                
                if avg_score > best_score:
                    best_score = avg_score
                    best_params = {'k': k, 'metric': metric}
    
    return best_params, best_score, results


def visualize_clusters(X, labels, centroids, title):
    """
    可视化聚类结果
    
    参数:
        X: 数据集
        labels: 聚类标签
        centroids: 聚类中心
        title: 图表标题
    """
    plt.figure(figsize=(10, 8))
    
    # 获取唯一的标签
    unique_labels = np.unique(labels)
    
    # 为每个聚类选择不同的颜色
    colors = plt.cm.rainbow(np.linspace(0, 1, len(unique_labels)))
    
    # 绘制数据点
    for i, label in enumerate(unique_labels):
        plt.scatter(
            X[labels == label, 0], 
            X[labels == label, 1], 
            c=[colors[i]], 
            label=f'Cluster {label}',
            alpha=0.5
        )
    
    # 绘制聚类中心
    plt.scatter(
        centroids[:, 0], 
        centroids[:, 1], 
        s=200, 
        marker='X', 
        c='black', 
        label='Centroids'
    )
    
    plt.title(title)
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    

def main():
    """主函数"""
    # 加载数据
    data = pd.read_csv('data.csv')
    
    # 提取特征列（假设数据集中的所有列都是特征）
    X = data.values
    
    # 数据标准化
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 定义待评估的参数
    k_values = [2, 3, 4, 5, 8, 10]
    distance_metrics = ['euclidean', 'manhattan']
    
    # 对不同数据规模进行聚类
    data_sizes = [200, 1000, 10000]
    
    for size in data_sizes:
        # 确保数据规模不超过实际数据量
        if size > X_scaled.shape[0]:
            print(f"数据集大小({X_scaled.shape[0]})小于要求的{size}条记录")
            continue
        
        print(f"\n===== 在前{size}条数据上进行聚类 =====")
        X_subset = X_scaled[:size]
        
        # 评估不同参数
        best_params, best_score, results = evaluate_kmeans(X_subset, k_values, distance_metrics)
        
        print(f"\n在前{size}条数据上的最佳参数: k={best_params['k']}, 距离度量={best_params['metric']}, 轮廓系数={best_score:.4f}")
        
        # 使用最佳参数重新训练模型
        best_kmeans = KMeans(k=best_params['k'], distance_metric=best_params['metric'])
        best_kmeans.fit(X_subset)
        
        # 对于高维数据，可以使用PCA将其降至2维进行可视化
        from sklearn.decomposition import PCA
        pca = PCA(n_components=2)
        X_pca = pca.fit_transform(X_subset)
        
        # 使用相同的标签进行可视化
        visualize_clusters(
            X_pca, 
            best_kmeans.labels, 
            pca.transform(best_kmeans.centroids),
            f"K-means聚类结果 (数据量: {size}, k={best_params['k']}, 距离度量={best_params['metric']})"
        )
        plt.savefig(f'kmeans_cluster_{size}.png')
        
    plt.show()


if __name__ == "__main__":
    main()