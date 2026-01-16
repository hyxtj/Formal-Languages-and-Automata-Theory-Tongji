import numpy as np

def count_strings_of_length_n(dfa, n):
    """
    计算DFA接受的长度为n的字符串个数
    
    参数:
    dfa: 字典，表示DFA，格式为:
        {
            'states': list,  # 状态列表，如 [0,1,2]
            'alphabet': list,  # 字母表，如 ['a','b']
            'transitions': dict,  # 转移函数，如 {(0,'a'):1, (0,'b'):0, ...}
            'start_state': int,  # 起始状态
            'accept_states': list  # 接受状态列表
        }
    n: int, 字符串长度
    """
    states = dfa['states']
    #状态的数量
    k = len(states)  
    start_state = dfa['start_state']
    accept_states = dfa['accept_states']
    
    state_to_index = {state: idx for idx, state in enumerate(states)} #状态索引映射
    
    # step1 构建转移矩阵A
    A = np.zeros((k, k), dtype=np.int64)
    
    for (from_state, symbol), to_state in dfa['transitions'].items():
        i = state_to_index[from_state]
        j = state_to_index[to_state]
        A[i][j] += 1
    
    # step2初始向量v (行向量)
    v = np.zeros((1, k), dtype=np.int64)
    v[0][state_to_index[start_state]] = 1
    
    #step3 计算矩阵幂 A^n 使用快速幂算法
    def matrix_power(matrix, power):
        """使用快速幂计算矩阵的幂次"""
        result = np.eye(len(matrix), dtype=np.int64)  # 单位矩阵
        base = matrix.copy()
        exponent = power
        
        while exponent > 0:
            if exponent % 2 == 1:
                result = np.dot(result, base)
            base = np.dot(base, base)
            exponent //= 2
        return result
    
    A_power_n = matrix_power(A, n)
    
    # 计算状态分布 u = v × A^n
    u = np.dot(v, A_power_n)
    
    # 统计接受状态的字符串数量
    count = 0
    for accept_state in accept_states:
        idx = state_to_index[accept_state]
        count += u[0][idx]
    
    return count


if __name__ == "__main__":
    # tc1: 接受所有以'a'结尾的字符串的DFA
    dfa1 = {
        'states': [0, 1],
        'alphabet': ['a', 'b'],
        'transitions': {
            (0, 'a'): 1,
            (0, 'b'): 0,
            (1, 'a'): 1,
            (1, 'b'): 0
        },
        'start_state': 0,
        'accept_states': [1]
    }
    
    # tc2: 接受所有包含偶数个'a'的字符串的DFA
    dfa2 = {
        'states': [0, 1],
        'alphabet': ['a', 'b'],
        'transitions': {
            (0, 'a'): 1,
            (0, 'b'): 0,
            (1, 'a'): 0,
            (1, 'b'): 1
        },
        'start_state': 0,
        'accept_states': [0]
    }
    

    n = 3
    result1 = count_strings_of_length_n(dfa1, n)
    result2 = count_strings_of_length_n(dfa2, n)
    
    print(f"DFA1 (以'a'结尾) 接受的长度为 {n} 的字符串个数: {result1}")
    print(f"DFA2 (偶数个'a') 接受的长度为 {n} 的字符串个数: {result2}")
    
    # 验证: 对于长度为3的字符串
    # DFA1: 只有最后一位是a的字符串被接受: * * a (2^2 = 4个)
    # DFA2: 偶数个a: 0个a(bbb), 2个a(aab, aba, baa) 共4个
    print(f"验证: 长度为3的字符串中:")
    print(f"  - 以'a'结尾的应该有 2^2 = 4 个")
    print(f"  - 有偶数个'a'的应该有 C(3,0) + C(3,2) = 1 + 3 = 4 个")

