$ErrorActionPreference='Stop'
$placements=@(
@{n='A1_Ruins_WestSentinel';m='SM_Cave_Ruins_Pillar_01';x=22500;y=-2500;z=1488;s=1.65;yaw=22},
@{n='A1_Ruins_NorthBrokenPillar';m='SM_Cave_Ruins_Pillar_03';x=24500;y=3000;z=1487;s=1.6;yaw=135},
@{n='A1_Ruins_UpperPathMarker';m='SM_Cave_Ruins_Pillar_01';x=29000;y=3500;z=1500;s=1.8;yaw=70},
@{n='A1_Ruins_EastBrokenPillar';m='SM_Cave_Ruins_Pillar_03';x=31000;y=0;z=1540;s=1.6;yaw=15},
@{n='A1_Ruins_SouthSentinel';m='SM_Cave_Ruins_Pillar_01';x=29500;y=-5000;z=1474;s=1.65;yaw=195},
@{n='A1_Ruins_EntryBrokenPillar';m='SM_Cave_Ruins_Pillar_03';x=26000;y=-6000;z=1499;s=1.4;yaw=110},
@{n='A1_Sanctuary_WestArch';m='SM_Cave_Ruins_Arch_00';x=32000;y=21000;z=5588;s=2;yaw=124},
@{n='A1_Sanctuary_EastArch';m='SM_Cave_Ruins_Arch_00';x=44000;y=13000;z=5674;s=2;yaw=15},
@{n='A1_Sanctuary_ThresholdPillar';m='SM_Cave_Ruins_Pillar_01';x=39500;y=19800;z=6744;s=2.1;yaw=34}
)
$created=@()
foreach($p in $placements){
$a=@{asset_path='/Game/Cave_Ruins/Meshes/'+$p.m;name=$p.n;xform=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=0;yaw=$p.yaw;roll=0};scale=@{x=$p.s;y=$p.s;z=$p.s}};snap_to_ground=$false}|ConvertTo-Json -Depth 9 -Compress
$r=& "$PSScriptRoot/mcp.ps1" -Toolset editor_toolset.toolsets.scene.SceneTools -Tool add_to_scene_from_asset -Arguments $a|ConvertFrom-Json
if(!$r.returnValue.refPath){throw "Spawn failed: $($p.n)"}
$created+=@{name=$p.n;actor=$r.returnValue}
$created|ConvertTo-Json -Depth 8|Set-Content "$PSScriptRoot/created.json"
}
$created|ConvertTo-Json -Depth 6 -Compress
