weights = [4,8,3,5,9,2,3,1,5,2,4,2,7,10,3,13,11,8]
values = [6,12,4,3,7,1,3,2,7,3,4,2,10,13,5,16,14,9]

maxValue = 0
bestItems = []

# 全組み合わせを調べる
for pattern in range(2 ** 18):

    totalWeight = 0
    totalValue = 0
    items = []

    # 品物1～18を順番に確認
    for i in range(18):

        # i番目の品物を選んでいるか判定
        if (pattern // (2 ** i)) % 2 == 1:

            totalWeight += weights[i]
            totalValue += values[i]
            items.append(i + 1)

    # 容量制限を超えていないか
    if totalWeight <= 45:

        # 今までより価値が高ければ更新
        if totalValue > maxValue:
            maxValue = totalValue
            bestItems = items

print("選んだ品物 =", bestItems)
print("最大価値 =", maxValue)
