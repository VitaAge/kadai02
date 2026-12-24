# kadai02 ![test](https://github.com/VitaAge/kadai02/actions/workflows/test.yml/badge.svg)

実行環境（Ubuntu / ロボット搭載コンピュータ）のCPU使用率・メモリ使用率を監視し、ROS 2トピックとして配信・警告表示を行うパッケージです。

## 動作確認環境
- OS: Ubuntu 22.04 LTS
- ROS 2: Humble Hawksbill
- Python: 3.10

## 必要なソフトウェア（ROS 2以外）
- Python 3
- psutil（Ubuntuパッケージ名: `python3-psutil`）

```bash
$sudo apt update$ sudo apt install -y python3-psutil
```

## ノードとトピック

### `monitor_pub`
1秒ごとにシステムのCPU使用率とメモリ使用率を取得し、トピックに配信します。

- Publishするトピック
  - `/cpu_usage` (`std_msgs/msg/Float32`): CPU使用率 [%]
  - `/mem_usage` (`std_msgs/msg/Float32`): メモリ使用率 [%]

### `alert_sub`
`/cpu_usage` と `/mem_usage` を購読し、しきい値を超えた場合に警告ログ（`WARN`）を出力します。

- Subscribeするトピック
  - `/cpu_usage` (`std_msgs/msg/Float32`)
  - `/mem_usage` (`std_msgs/msg/Float32`)
- パラメータ
  - `cpu_threshold` (`double`, デフォルト: `80.0`): CPU使用率の警告しきい値 [%]
  - `mem_threshold` (`double`, デフォルト: `80.0`): メモリ使用率の警告しきい値 [%]

## 実行方法

```bash
$ ros2 launch kadai02 sys_monitor.launch.py
```

しきい値を変更して実行する例です。

```bash
$ ros2 run kadai02 alert_sub --ros-args -p cpu_threshold:=50.0 -p mem_threshold:=70.0
```

## テスト

GitHub Actionsにてビルドおよびトピック通信（通常ログ `CPU:` / `MEM:`、警告ログ `HIGH CPU:` / `HIGH MEM:` の出力）の自動テストを実行しています。ローカルで実行する場合は、以下のコマンドを使います。

```bash
$ bash test/test.bash
```

## ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Yamada Itsuki
