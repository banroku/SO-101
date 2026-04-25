<# record_once.ps1 #>
lerobot-record `
  --robot.type=so101_follower `
  --robot.port=COM3 `
  --robot.id=my_follower_arm `
  --teleop.type=so101_leader `
  --teleop.port=COM4 `
  --teleop.id=my_leader_arm `
  --dataset.repo_id=local/test `
  --dataset.num_episodes=1 `
  --dataset.single_task="pick_and_place" `
  --dataset.push_to_hub=false
