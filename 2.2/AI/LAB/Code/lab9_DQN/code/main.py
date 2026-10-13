import argparse
import warnings
import gym
import os
import numpy as np
import matplotlib.pyplot as plt
from agent_dir.agent_dqn import AgentDQN

# 忽略无关警告
warnings.filterwarnings("ignore", category=DeprecationWarning)
# 设置matplotlib中文字体
plt.rcParams["font.sans-serif"] = ["SimHei"]


def parse():
    parser = argparse.ArgumentParser(description="SYSU_AI_DQN")
    parser.add_argument('--train_dqn', default=True, type=bool, help='whether train DQN')
    parser.add_argument('--env_name', default="CartPole-v0", type=str, help='environment name')
    parser.add_argument('--hidden_size', default=128, type=int, help='neural network hidden size')
    parser.add_argument('--lr', default=0.001, type=float, help='learning rate')
    parser.add_argument('--lr_min', default=0.00005, type=float, help='minimum learning rate')
    parser.add_argument('--lr_decay', default=0.9, type=float, help='learning rate decay factor')
    parser.add_argument('--lr_decay_freq', default=500, type=int, help='learning rate decay frequency')
    parser.add_argument('--gamma', default=0.95, type=float, help='discount factor')
    parser.add_argument('--n_frames', default=50, type=int, help='number of frames to train')
    parser.add_argument('--batch_size', default=128, type=int, help='batch size')
    parser.add_argument('--buffer_size', default=4000, type=int, help='replay buffer size')
    parser.add_argument('--update_target_freq', default=10, type=int, help='target network update frequency')
    parser.add_argument('--epsilon', default=1.0, type=float, help='initial exploration rate')
    parser.add_argument('--epsilon_min', default=0.0001, type=float, help='minimum exploration rate')
    parser.add_argument('--epsilon_decay', default=0.996, type=float, help='exploration rate decay factor')
    parser.add_argument('--seeds', nargs="+", type=int, default=[1111, 2222, 6179], help='random seeds')
    parser.add_argument('--log_dir', default="./result", type=str, help='directory for storing results')
    
    args = parser.parse_args()
    return args


def run(args):
    os.makedirs(args.log_dir, exist_ok=True)
    experiment_results = []  # 存储所有实验的奖励记录
    # 对于每个种子，运行一次完整实验
    for current_seed in args.seeds:
        # 创建环境
        env = gym.make(args.env_name, render_mode="rgb_array")
        # 设置种子
        args.seed = current_seed
        
        # 创建并训练DQN智能体
        agent = AgentDQN(env, args)
        
        if args.train_dqn:
            agent.train()
            episode_returns = agent.historical_returns  # 获取训练过程中的奖励记录
            experiment_results.append(episode_returns)

    # 可视化结果
    visualize_results(experiment_results, args.log_dir)


def visualize_results(experiment_results, log_dir):
    # 统一所有奖励序列的长度
    shortest_len = min([len(returns) for returns in experiment_results])
    experiment_results = [returns[:shortest_len] for returns in experiment_results]
    # 转换为numpy数组，便于计算统计量
    experiment_results = np.array(experiment_results)
    return_deviation = np.std(experiment_results, axis=0)  # 计算每个时间步的奖励标准差
    # 创建结果可视化图表
    plt.figure()
    # 绘制每个实验的奖励曲线
    for trial_idx, returns in enumerate(experiment_results):
        plt.plot(returns[:shortest_len], label=f"实验{trial_idx+1} 奖励")
    # 绘制奖励标准差曲线
    plt.plot(return_deviation[:shortest_len], label="奖励标准差", color="gray")

    # 添加图表元素
    plt.legend()
    plt.xlabel("批次")
    plt.ylabel("奖励值")
    plt.title("实验奖励和标准差")

    # 保存图表到文件
    plt.savefig(log_dir + "/result.png")
    
    # 创建子图布局的结果图
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle("DQN训练结果分析", fontsize=16)
    
    # 绘制三次实验的结果，每个实验一个子图
    for trial_idx in range(3):
        row, col = trial_idx // 2, trial_idx % 2
        current_ax = axs[row, col]
        current_ax.plot(experiment_results[trial_idx][:shortest_len], label=f"实验{trial_idx+1}")
        current_ax.set_title(f"实验{trial_idx+1}的训练奖励")
        current_ax.set_xlabel("批次")
        current_ax.set_ylabel("奖励值")
        current_ax.legend()
        current_ax.grid(True, linestyle='--', alpha=0.7)
    
    # 绘制奖励标准差
    std_ax = axs[1, 1]
    std_ax.plot(return_deviation[:shortest_len], color="red")
    std_ax.set_title("三次实验的奖励标准差")
    std_ax.set_xlabel("批次")
    std_ax.set_ylabel("标准差")
    std_ax.set_ylim(0, 200)  # 设置标准差纵坐标最大值为200
    std_ax.grid(True, linestyle='--', alpha=0.7)
    
    # 调整子图间距
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # 保存子图结果
    plt.savefig(log_dir + "/module.png")
    plt.close()

    # 打印结果数据
    print(f"Rewards: {experiment_results}")
    print(f"奖励标准差: {return_deviation}")


if __name__ == '__main__':
    args = parse()
    run(args)
