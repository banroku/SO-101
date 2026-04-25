<# run_remote_manipulation.ps1 #>
lerobot-teleoperate `
    --robot.type=so101_follower `
    --robot.port=COM6 `
    --robot.id=my_follower_arm `
    --teleop.type=so101_leader `
    --teleop.port=COM7 `
    --teleop.id=my_leader_arm 