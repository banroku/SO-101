<# run_teached_move.ps1 #>
lerobot-replay `
  --robot.type=so101_follower `
  --robot.port=COM3 `
  --robot.id=my_follower_arm `
  --dataset.repo_id=local/test `
  --dataset.episode=0
