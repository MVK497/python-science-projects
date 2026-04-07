#!/usr/bin/env python3
"""
测试 Hartree-Fock 程序的基本功能
"""

import numpy as np
from hartree_fock import hartree_fock, get_eri, S, T, V

def test_integrals():
    """测试积分矩阵的基本属性"""
    print("测试积分矩阵...")

    # 检查矩阵维度
    nbf = 7
    assert S.shape == (nbf, nbf), f"S 矩阵维度错误: {S.shape}"
    assert T.shape == (nbf, nbf), f"T 矩阵维度错误: {T.shape}"
    assert V.shape == (nbf, nbf), f"V 矩阵维度错误: {V.shape}"

    # 检查对称性
    assert np.allclose(S, S.T), "S 矩阵不对称"
    assert np.allclose(T, T.T), "T 矩阵不对称"
    assert np.allclose(V, V.T), "V 矩阵不对称"

    # 检查正定性 (动能矩阵应该是正定的)
    eigvals_T = np.linalg.eigvals(T)
    assert np.all(eigvals_T > -1e-10), f"T 矩阵特征值异常: {eigvals_T}"

    print("✓ 积分矩阵测试通过")

def test_eri_symmetry():
    """测试两电子积分的对称性"""
    print("测试两电子积分对称性...")

    nbf = 7
    for i in range(nbf):
        for j in range(nbf):
            for k in range(nbf):
                for l in range(nbf):
                    eri1 = get_eri(i,j,k,l)
                    eri2 = get_eri(j,i,k,l)
                    eri3 = get_eri(i,j,l,k)
                    eri4 = get_eri(k,l,i,j)
                    assert abs(eri1 - eri2) < 1e-10, f"ERI 对称性错误: ({i},{j},{k},{l})"
                    assert abs(eri1 - eri3) < 1e-10, f"ERI 对称性错误: ({i},{j},{k},{l})"
                    assert abs(eri1 - eri4) < 1e-10, f"ERI 对称性错误: ({i},{j},{k},{l})"

    print("✓ 两电子积分对称性测试通过")

def test_hf_convergence():
    """测试 HF 计算收敛"""
    print("测试 HF 计算...")

    energy, orbitals = hartree_fock()

    # 基本合理性检查
    assert energy < 0, f"能量应该是负数: {energy}"
    assert len(orbitals) == 7, f"轨道数错误: {len(orbitals)}"

    # 水分子 HF/STO-3G 能量应该在合理范围内 (负值)
    assert -120 < energy < -70, f"能量范围异常: {energy}"

    print(".6f")
    print(f"✓ HF 计算测试通过")

if __name__ == "__main__":
    print("开始测试 Hartree-Fock 程序...")
    print()

    try:
        test_integrals()
        test_eri_symmetry()
        test_hf_convergence()

        print()
        print("🎉 所有测试通过! Hartree-Fock 程序运行正常。")

    except Exception as e:
        print(f"❌ 测试失败: {e}")
        raise

    # 暂停程序，等待用户按回车键
    input("\n按回车键退出程序...")
