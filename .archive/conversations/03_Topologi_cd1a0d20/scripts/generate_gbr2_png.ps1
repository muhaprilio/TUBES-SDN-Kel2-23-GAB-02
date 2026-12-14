Add-Type -AssemblyName System.Drawing

$width  = 2400
$height = 1536
$bmp = New-Object System.Drawing.Bitmap($width, $height)

$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode      = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
$g.TextRenderingHint  = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g.InterpolationMode  = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.PixelOffsetMode    = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$g.Clear([System.Drawing.Color]::White)

function New-RoundedRectPath {
    param([float]$x, [float]$y, [float]$w, [float]$h, [float]$r)
    $path = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = $r * 2
    $path.AddArc($x, $y, $d, $d, 180, 90)
    $path.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $path.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $path.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $path.CloseFigure()
    return $path
}

function Draw-Zone {
    param([float]$x, [float]$y, [float]$w, [float]$h, [float]$r, $fillCol, $borderCol, [float]$bw = 3, [bool]$dashed = $false)
    $path = New-RoundedRectPath $x $y $w $h $r
    $br = New-Object System.Drawing.SolidBrush($fillCol)
    $pn = New-Object System.Drawing.Pen($borderCol, $bw)
    if ($dashed) { $pn.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash }
    $g.FillPath($br, $path)
    $g.DrawPath($pn, $path)
    $path.Dispose(); $br.Dispose(); $pn.Dispose()
}

function Draw-PillBadge {
    param([float]$cx, [float]$cy, [float]$w, [float]$h, [string]$text, $bgCol, $borderCol, $textCol, $font)
    $x = $cx - ($w / 2)
    $y = $cy - ($h / 2)
    $path = New-RoundedRectPath $x $y $w $h ($h / 2)
    $br = New-Object System.Drawing.SolidBrush($bgCol)
    $pn = New-Object System.Drawing.Pen($borderCol, 2.5)
    $tb = New-Object System.Drawing.SolidBrush($textCol)
    $g.FillPath($br, $path)
    $g.DrawPath($pn, $path)
    $g.DrawString($text, $font, $tb, $cx, $cy, $sfCenter)
    $path.Dispose(); $br.Dispose(); $pn.Dispose(); $tb.Dispose()
}

# Formal Cisco/IEEE 2.5D Network Switch Icon
function Draw-FormalSwitchIcon {
    param([float]$cx, [float]$cy, $topCol, $frontCol, $borderCol)
    $w = 112; $h = 44; $depth = 18
    $x = $cx - ($w / 2); $y = $cy - ($h / 2)

    # Top parallelogram (3D isometric-like top face)
    $topPts = @(
        [System.Drawing.PointF]::new($x + 14, $y - $depth),
        [System.Drawing.PointF]::new($x + $w + 14, $y - $depth),
        [System.Drawing.PointF]::new($x + $w, $y),
        [System.Drawing.PointF]::new($x, $y)
    )
    # Right side face
    $sidePts = @(
        [System.Drawing.PointF]::new($x + $w, $y),
        [System.Drawing.PointF]::new($x + $w + 14, $y - $depth),
        [System.Drawing.PointF]::new($x + $w + 14, $y + $h - $depth),
        [System.Drawing.PointF]::new($x + $w, $y + $h)
    )
    $brTop   = New-Object System.Drawing.SolidBrush($topCol)
    $brFront = New-Object System.Drawing.SolidBrush($frontCol)
    $brSide  = New-Object System.Drawing.SolidBrush($borderCol)
    $penBd   = New-Object System.Drawing.Pen($borderCol, 2.8)
    $penArr  = New-Object System.Drawing.Pen([System.Drawing.Color]::White, 3.2)
    $penArr.StartCap = [System.Drawing.Drawing2D.LineCap]::Round
    $penArr.EndCap   = [System.Drawing.Drawing2D.LineCap]::Round

    $g.FillPolygon($brTop, $topPts)
    $g.FillPolygon($brSide, $sidePts)
    $g.FillRectangle($brFront, $x, $y, $w, $h)
    $g.DrawPolygon($penBd, $topPts)
    $g.DrawPolygon($penBd, $sidePts)
    $g.DrawRectangle($penBd, $x, $y, $w, $h)

    # 4 directional switching arrows on front face
    $y1 = $y + 14; $y2 = $y + 30
    # Left-to-right upper arrow
    $g.DrawLine($penArr, $x + 18, $y1, $x + 54, $y1)
    $g.DrawLine($penArr, $x + 46, $y1 - 5, $x + 54, $y1)
    $g.DrawLine($penArr, $x + 46, $y1 + 5, $x + 54, $y1)
    # Right-to-left upper-right arrow
    $g.DrawLine($penArr, $x + 94, $y1, $x + 64, $y1)
    $g.DrawLine($penArr, $x + 72, $y1 - 5, $x + 64, $y1)
    $g.DrawLine($penArr, $x + 72, $y1 + 5, $x + 64, $y1)
    # Right-to-left lower-left arrow
    $g.DrawLine($penArr, $x + 54, $y2, $x + 18, $y2)
    $g.DrawLine($penArr, $x + 26, $y2 - 5, $x + 18, $y2)
    $g.DrawLine($penArr, $x + 26, $y2 + 5, $x + 18, $y2)
    # Left-to-right lower-right arrow
    $g.DrawLine($penArr, $x + 64, $y2, $x + 94, $y2)
    $g.DrawLine($penArr, $x + 86, $y2 - 5, $x + 94, $y2)
    $g.DrawLine($penArr, $x + 86, $y2 + 5, $x + 94, $y2)

    $brTop.Dispose(); $brFront.Dispose(); $brSide.Dispose(); $penBd.Dispose(); $penArr.Dispose()
}

# Formal SDN Controller Server Tower Icon
function Draw-ControllerIcon {
    param([float]$cx, [float]$cy, $fillCol, $borderCol)
    $w = 56; $h = 68
    $x = $cx - ($w / 2); $y = $cy - ($h / 2)
    $p = New-RoundedRectPath $x $y $w $h 8
    $br = New-Object System.Drawing.SolidBrush($fillCol)
    $pn = New-Object System.Drawing.Pen($borderCol, 3)
    $wPen = New-Object System.Drawing.Pen([System.Drawing.Color]::White, 2.8)
    $g.FillPath($br, $p)
    $g.DrawPath($pn, $p)
    # 3 rack slots
    $g.DrawLine($wPen, $x + 10, $y + 18, $x + $w - 10, $y + 18)
    $g.DrawLine($wPen, $x + 10, $y + 34, $x + $w - 10, $y + 34)
    $g.DrawLine($wPen, $x + 10, $y + 50, $x + $w - 10, $y + 50)
    $dotBr = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(167, 243, 208))
    $g.FillEllipse($dotBr, $x + $w - 16, $y + 10, 6, 6)
    $g.FillEllipse($dotBr, $x + $w - 16, $y + 26, 6, 6)
    $p.Dispose(); $br.Dispose(); $pn.Dispose(); $wPen.Dispose(); $dotBr.Dispose()
}

# Formal Host Workstation / Server Icon
function Draw-FormalHostIcon {
    param([float]$cx, [float]$cy, $fillCol, $borderCol)
    # Monitor
    $mw = 68; $mh = 44
    $mx = $cx - ($mw / 2); $my = $cy - 28
    $p = New-RoundedRectPath $mx $my $mw $mh 6
    $br = New-Object System.Drawing.SolidBrush($fillCol)
    $pn = New-Object System.Drawing.Pen($borderCol, 3)
    $g.FillPath($br, $p)
    $g.DrawPath($pn, $p)
    # Inner screen
    $scrBr = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)
    $g.FillRectangle($scrBr, $mx + 7, $my + 7, $mw - 14, $mh - 14)
    # Terminal lines inside screen
    $tPen = New-Object System.Drawing.Pen($borderCol, 2.2)
    $g.DrawLine($tPen, $mx + 13, $my + 16, $mx + 38, $my + 16)
    $g.DrawLine($tPen, $mx + 13, $my + 24, $mx + 48, $my + 24)
    # Stand & base
    $g.DrawLine($pn, $cx, $my + $mh, $cx, $my + $mh + 10)
    $g.DrawLine($pn, $cx - 22, $my + $mh + 10, $cx + 22, $my + $mh + 10)
    $p.Dispose(); $br.Dispose(); $pn.Dispose(); $scrBr.Dispose(); $tPen.Dispose()
}

# Bidirectional vertical arrow for Southbound API
function Draw-SouthboundArrow {
    param([float]$x, [float]$yTop, [float]$yBot, $color)
    $pen = New-Object System.Drawing.Pen($color, 4)
    $pen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
    $g.DrawLine($pen, $x, $yTop + 12, $x, $yBot - 12)
    $br = New-Object System.Drawing.SolidBrush($color)
    $upPts = @(
        [System.Drawing.PointF]::new($x, $yTop),
        [System.Drawing.PointF]::new($x - 10, $yTop + 16),
        [System.Drawing.PointF]::new($x + 10, $yTop + 16)
    )
    $dnPts = @(
        [System.Drawing.PointF]::new($x, $yBot),
        [System.Drawing.PointF]::new($x - 10, $yBot - 16),
        [System.Drawing.PointF]::new($x + 10, $yBot - 16)
    )
    $g.FillPolygon($br, $upPts)
    $g.FillPolygon($br, $dnPts)
    $pen.Dispose(); $br.Dispose()
}

$sfCenter = New-Object System.Drawing.StringFormat
$sfCenter.Alignment     = [System.Drawing.StringAlignment]::Center
$sfCenter.LineAlignment = [System.Drawing.StringAlignment]::Center

$sfLeft = New-Object System.Drawing.StringFormat
$sfLeft.Alignment     = [System.Drawing.StringAlignment]::Near
$sfLeft.LineAlignment = [System.Drawing.StringAlignment]::Center

$fontZone  = New-Object System.Drawing.Font("Segoe UI", 15, [System.Drawing.FontStyle]::Bold)
$fontNode  = New-Object System.Drawing.Font("Segoe UI", 17, [System.Drawing.FontStyle]::Bold)
$fontSub   = New-Object System.Drawing.Font("Segoe UI", 13.5, [System.Drawing.FontStyle]::Regular)
$fontBadge = New-Object System.Drawing.Font("Segoe UI", 13, [System.Drawing.FontStyle]::Bold)
$fontLeg   = New-Object System.Drawing.Font("Segoe UI", 13, [System.Drawing.FontStyle]::Regular)

# Palette (IEEE clean academic + high contrast)
$colDark    = [System.Drawing.Color]::FromArgb(15, 23, 42)
$colMuted   = [System.Drawing.Color]::FromArgb(71, 85, 105)

$colCtrlZoneBg = [System.Drawing.Color]::FromArgb(250, 245, 255)
$colCtrlBd     = [System.Drawing.Color]::FromArgb(109, 40, 217)
$colCtrlIcon   = [System.Drawing.Color]::FromArgb(124, 58, 237)

$colDataZoneBg = [System.Drawing.Color]::FromArgb(248, 250, 252)
$colDataBd     = [System.Drawing.Color]::FromArgb(148, 163, 184)

$colSpineTop   = [System.Drawing.Color]::FromArgb(96, 165, 250)
$colSpineFront = [System.Drawing.Color]::FromArgb(37, 99, 235)
$colSpineBd    = [System.Drawing.Color]::FromArgb(29, 78, 216)

$colLeafTop    = [System.Drawing.Color]::FromArgb(45, 212, 191)
$colLeafFront  = [System.Drawing.Color]::FromArgb(13, 148, 136)
$colLeafBd     = [System.Drawing.Color]::FromArgb(15, 118, 110)

$colHostFill   = [System.Drawing.Color]::FromArgb(245, 158, 11)
$colHostBd     = [System.Drawing.Color]::FromArgb(180, 83, 9)

$brushDark  = New-Object System.Drawing.SolidBrush($colDark)
$brushMuted = New-Object System.Drawing.SolidBrush($colMuted)
$brushCtrl  = New-Object System.Drawing.SolidBrush($colCtrlBd)
$brushSpine = New-Object System.Drawing.SolidBrush($colSpineBd)
$brushLeaf  = New-Object System.Drawing.SolidBrush($colLeafBd)
$brushHost  = New-Object System.Drawing.SolidBrush($colHostBd)

# =====================================================================
# 1. CONTROL PLANE ZONE (Top)
# =====================================================================
Draw-Zone 60 36 2280 184 18 $colCtrlZoneBg $colCtrlBd 3 $true
$g.DrawString("CONTROL PLANE", $fontZone, $brushCtrl, 92, 68, $sfLeft)

# Controller card centered
Draw-Zone 720 62 960 132 16 ([System.Drawing.Color]::White) $colCtrlBd 3.5 $false
Draw-ControllerIcon 795 128 $colCtrlIcon $colCtrlBd
$g.DrawString("Ryu SDN Controller (c0)", $fontNode, $brushDark, 855, 104, $sfLeft)
$g.DrawString("OpenFlow 1.3  |  ryu.app.simple_switch_stp_13 (Anti-Loop STP)", $fontSub, $brushCtrl, 855, 146, $sfLeft)

# =====================================================================
# 2. SOUTHBOUND INTERFACE SEPARATOR (Clean, Zero Wrapping Lines!)
# =====================================================================
$sbLinePen = New-Object System.Drawing.Pen($colCtrlBd, 2.5)
$sbLinePen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dot
$g.DrawLine($sbLinePen, 60, 276, 2340, 276)
$sbLinePen.Dispose()

Draw-SouthboundArrow 1200 222 330 $colCtrlBd
Draw-PillBadge 1200 276 700 42 "Southbound API: OpenFlow 1.3 Control Channel (c0 <-> s1..s8 Only)" ([System.Drawing.Color]::FromArgb(245, 243, 255)) $colCtrlBd $colCtrlBd $fontBadge

# =====================================================================
# 3. DATA PLANE ZONE (OpenFlow Switches ONLY: s1..s8)
# =====================================================================
Draw-Zone 60 334 2280 734 18 $colDataZoneBg $colDataBd 3 $false
$g.DrawString("DATA PLANE  (OpenFlow 1.3 Switches: s1-s8, 15 Full-Mesh Links)", $fontZone, $brushDark, 92, 368, $sfLeft)

# Subtle tier bands inside Data Plane
Draw-Zone 95 402 2210 202 14 ([System.Drawing.Color]::White) ([System.Drawing.Color]::FromArgb(219, 234, 254)) 2.2 $false
$g.DrawString("SPINE LAYER (5 Switches)", $fontBadge, $brushSpine, 122, 428, $sfLeft)

Draw-Zone 95 836 2210 202 14 ([System.Drawing.Color]::White) ([System.Drawing.Color]::FromArgb(204, 251, 241)) 2.2 $false
$g.DrawString("LEAF LAYER (3 Switches)", $fontBadge, $brushLeaf, 122, 862, $sfLeft)

# =====================================================================
# 3B. END-HOST LAYER ZONE (Separate Box OUTSIDE OpenFlow Data Plane)
# =====================================================================
Draw-Zone 60 1152 2280 232 18 ([System.Drawing.Color]::FromArgb(255, 253, 245)) $colHostBd 2.8 $false
$g.DrawString("END-HOST LAYER  (6 Hosts — Non-OpenFlow)", $fontZone, $brushHost, 1200, 1358, $sfCenter)

# Node coordinates
$spineXs = @(320, 760, 1200, 1640, 2080)
$spineIconY = 488
$spineLinkY = 588  # bottom of spine node anchor

$leafXs = @(520, 1200, 1880)
$leafIconY = 922
$leafTopLinkY = 878
$leafBotLinkY = 1022

$hostXs = @(350, 690, 1030, 1370, 1710, 2050)
$hostIconY = 1222
$hostTopLinkY = 1188

# =====================================================================
# 4. DRAW 15 FULL BIPARTITE MESH LINKS (Spine <-> Leaf)
# =====================================================================
$meshPen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(205, 51, 65, 85), 3.4)
foreach ($lx in $leafXs) {
    foreach ($sx in $spineXs) {
        $g.DrawLine($meshPen, $lx, $leafTopLinkY, $sx, $spineLinkY)
    }
}
$meshPen.Dispose()

# Spine-Leaf Link Spec Badge (centered cleanly in the middle of fabric)
Draw-PillBadge 1200 722 520 42 "Spine-Leaf Links (15 Full Mesh): 100 Mbps, 2 ms" ([System.Drawing.Color]::White) ([System.Drawing.Color]::FromArgb(51, 65, 85)) $colDark $fontBadge

# =====================================================================
# 5. DRAW 6 ACCESS LINKS (Leaf <-> Host)
# =====================================================================
$accPen = New-Object System.Drawing.Pen($colHostBd, 3.8)
$g.DrawLine($accPen, $leafXs[0] - 32, $leafBotLinkY, $hostXs[0], $hostTopLinkY)
$g.DrawLine($accPen, $leafXs[0] + 32, $leafBotLinkY, $hostXs[1], $hostTopLinkY)
$g.DrawLine($accPen, $leafXs[1] - 32, $leafBotLinkY, $hostXs[2], $hostTopLinkY)
$g.DrawLine($accPen, $leafXs[1] + 32, $leafBotLinkY, $hostXs[3], $hostTopLinkY)
$g.DrawLine($accPen, $leafXs[2] - 32, $leafBotLinkY, $hostXs[4], $hostTopLinkY)
$g.DrawLine($accPen, $leafXs[2] + 32, $leafBotLinkY, $hostXs[5], $hostTopLinkY)
$accPen.Dispose()

# Access Link Spec Badges (centered in the clean gap between Data Plane & End-Host Layer)
Draw-PillBadge 860 1110 340 38 "Access Links: 100 Mbps, 1 ms" ([System.Drawing.Color]::FromArgb(255, 251, 235)) $colHostBd $colHostBd $fontBadge
Draw-PillBadge 1540 1110 340 38 "Access Links: 100 Mbps, 1 ms" ([System.Drawing.Color]::FromArgb(255, 251, 235)) $colHostBd $colHostBd $fontBadge

# =====================================================================
# 6. DRAW 5 SPINE SWITCHES (Formal Icons + Labels)
# =====================================================================
for ($i = 0; $i -lt 5; $i++) {
    $cx = $spineXs[$i]
    # Clean white halo behind node label
    Draw-Zone ($cx - 125) 446 250 142 12 ([System.Drawing.Color]::FromArgb(245, 250, 255)) ([System.Drawing.Color]::FromArgb(191, 219, 254)) 2 $false
    Draw-FormalSwitchIcon ($cx - 6) $spineIconY $colSpineTop $colSpineFront $colSpineBd
    $g.DrawString("s$($i+1) (Spine-$($i+1))", $fontNode, $brushDark, $cx, 536, $sfCenter)
    $g.DrawString("DPID: 0000...000$($i+1)", $fontSub, $brushMuted, $cx, 568, $sfCenter)
}

# =====================================================================
# 7. DRAW 3 LEAF SWITCHES (Formal Icons + Labels)
# =====================================================================
for ($i = 0; $i -lt 3; $i++) {
    $cx = $leafXs[$i]
    $swNum = $i + 6
    Draw-Zone ($cx - 135) 880 270 142 12 ([System.Drawing.Color]::FromArgb(240, 253, 250)) ([System.Drawing.Color]::FromArgb(153, 246, 228)) 2 $false
    Draw-FormalSwitchIcon ($cx - 6) $leafIconY $colLeafTop $colLeafFront $colLeafBd
    $g.DrawString("s$swNum (Leaf-$($i+1))", $fontNode, $brushDark, $cx, 970, $sfCenter)
    $g.DrawString("DPID: 0000...000$swNum", $fontSub, $brushMuted, $cx, 1002, $sfCenter)
}

# =====================================================================
# 8. DRAW 6 HOSTS (Formal Icons + IP + Role)
# =====================================================================
$hostData = @(
    @{ name="h1 (Client)"; ip="10.0.0.1" },
    @{ name="h2 (BG)";     ip="10.0.0.2" },
    @{ name="h3 (BG)";     ip="10.0.0.3" },
    @{ name="h4 (BG)";     ip="10.0.0.4" },
    @{ name="h5 (Server)"; ip="10.0.0.5" },
    @{ name="h6 (BG)";     ip="10.0.0.6" }
)
for ($i = 0; $i -lt 6; $i++) {
    $cx = $hostXs[$i]
    Draw-Zone ($cx - 108) 1186 216 138 12 ([System.Drawing.Color]::White) ([System.Drawing.Color]::FromArgb(251, 191, 36)) 2.2 $false
    Draw-FormalHostIcon $cx $hostIconY $colHostFill $colHostBd
    $g.DrawString($hostData[$i].name, $fontNode, $brushDark, $cx, 1268, $sfCenter)
    $g.DrawString($hostData[$i].ip, $fontSub, $brushMuted, $cx, 1300, $sfCenter)
}

# =====================================================================
# 9. COMPACT FOOTER LEGEND (Clean IEEE Style)
# =====================================================================
Draw-Zone 60 1418 2280 80 12 ([System.Drawing.Color]::FromArgb(248, 250, 252)) ([System.Drawing.Color]::FromArgb(203, 213, 225)) 2 $false

$g.DrawString("Legenda:", $fontBadge, $brushDark, 96, 1458, $sfLeft)

$lp1 = New-Object System.Drawing.Pen($colCtrlBd, 4); $lp1.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$g.DrawLine($lp1, 215, 1458, 290, 1458); $lp1.Dispose()
$g.DrawString("OpenFlow 1.3 Control (Switches Only)", $fontLeg, $brushDark, 305, 1458, $sfLeft)

$lp2 = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(51, 65, 85), 4)
$g.DrawLine($lp2, 740, 1458, 815, 1458); $lp2.Dispose()
$g.DrawString("Spine-Leaf Fabric (100 Mbps, 2 ms)", $fontLeg, $brushDark, 830, 1458, $sfLeft)

$lp3 = New-Object System.Drawing.Pen($colHostBd, 4)
$g.DrawLine($lp3, 1275, 1458, 1350, 1458); $lp3.Dispose()
$g.DrawString("Access Link Host-Leaf (100 Mbps, 1 ms)", $fontLeg, $brushDark, 1365, 1458, $sfLeft)

$g.DrawString("Ref: Sultan et al. (2020), Sec. III.A", $fontLeg, $brushMuted, 1900, 1458, $sfLeft)

$outPath = "C:\Users\Pongo\Documents\SDN TUBES\diagrams\gbr2_rancangan.png"
$g.Dispose()
$bmp.SetResolution(300, 300)
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output "Saved 300 DPI PNG: $outPath"
