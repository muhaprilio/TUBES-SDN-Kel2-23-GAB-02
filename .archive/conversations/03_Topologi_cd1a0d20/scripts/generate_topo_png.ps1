Add-Type -AssemblyName System.Drawing

$width = 2400
$height = 1600
$bmp = New-Object System.Drawing.Bitmap($width, $height)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
$g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality

# White background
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

function Draw-Card {
    param([float]$x, [float]$y, [float]$w, [float]$h, [float]$r, $fillColor, $borderColor, [float]$borderW = 4)
    $path = New-RoundedRectPath $x $y $w $h $r
    $shadowPath = New-RoundedRectPath ($x + 4) ($y + 6) $w $h $r
    $shadowBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(22, 15, 23, 42))
    $g.FillPath($shadowBrush, $shadowPath)
    $brush = New-Object System.Drawing.SolidBrush($fillColor)
    $pen = New-Object System.Drawing.Pen($borderColor, $borderW)
    $g.FillPath($brush, $path)
    $g.DrawPath($pen, $path)
    $shadowPath.Dispose(); $shadowBrush.Dispose(); $path.Dispose(); $brush.Dispose(); $pen.Dispose()
}

function Draw-SwitchIcon {
    param([float]$cx, [float]$cy, $color)
    $pen = New-Object System.Drawing.Pen($color, 3)
    $rect = New-Object System.Drawing.RectangleF(($cx - 22), ($cy - 14), 44, 28)
    $g.DrawRectangle($pen, $rect.X, $rect.Y, $rect.Width, $rect.Height)
    # Cross arrows inside switch box
    $g.DrawLine($pen, $cx - 14, $cy - 6, $cx + 14, $cy - 6)
    $g.DrawLine($pen, $cx + 8, $cy - 10, $cx + 14, $cy - 6)
    $g.DrawLine($pen, $cx + 8, $cy - 2, $cx + 14, $cy - 6)
    $g.DrawLine($pen, $cx + 14, $cy + 6, $cx - 14, $cy + 6)
    $g.DrawLine($pen, $cx - 8, $cy + 2, $cx - 14, $cy + 6)
    $g.DrawLine($pen, $cx - 8, $cy + 10, $cx - 14, $cy + 6)
    $pen.Dispose()
}

function Draw-HostIcon {
    param([float]$cx, [float]$cy, $color)
    $pen = New-Object System.Drawing.Pen($color, 2.8)
    $g.DrawRectangle($pen, $cx - 18, $cy - 14, 36, 22)
    $g.DrawLine($pen, $cx - 6, $cy + 8, $cx + 6, $cy + 8)
    $g.DrawLine($pen, $cx - 14, $cy + 14, $cx + 14, $cy + 14)
    $pen.Dispose()
}

$sfCenter = New-Object System.Drawing.StringFormat
$sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfCenter.LineAlignment = [System.Drawing.StringAlignment]::Center

$sfLeft = New-Object System.Drawing.StringFormat
$sfLeft.Alignment = [System.Drawing.StringAlignment]::Near
$sfLeft.LineAlignment = [System.Drawing.StringAlignment]::Center

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 26, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 15, [System.Drawing.FontStyle]::Regular)
$fontBand     = New-Object System.Drawing.Font("Segoe UI", 13, [System.Drawing.FontStyle]::Bold)
$fontNode     = New-Object System.Drawing.Font("Segoe UI", 17, [System.Drawing.FontStyle]::Bold)
$fontSub      = New-Object System.Drawing.Font("Segoe UI", 12.5, [System.Drawing.FontStyle]::Regular)
$fontSmall    = New-Object System.Drawing.Font("Segoe UI", 12, [System.Drawing.FontStyle]::Regular)

$colDark    = [System.Drawing.Color]::FromArgb(15, 23, 42)
$colMuted   = [System.Drawing.Color]::FromArgb(71, 85, 105)
$colBandBg  = [System.Drawing.Color]::FromArgb(248, 250, 252)
$colBandBd  = [System.Drawing.Color]::FromArgb(226, 232, 240)

$colCtrlBg  = [System.Drawing.Color]::FromArgb(245, 243, 255)
$colCtrlBd  = [System.Drawing.Color]::FromArgb(124, 58, 237)
$colSpineBg = [System.Drawing.Color]::FromArgb(239, 246, 255)
$colSpineBd = [System.Drawing.Color]::FromArgb(37, 99, 235)
$colLeafBg  = [System.Drawing.Color]::FromArgb(240, 253, 250)
$colLeafBd  = [System.Drawing.Color]::FromArgb(13, 148, 136)
$colHostBg  = [System.Drawing.Color]::FromArgb(255, 251, 235)
$colHostBd  = [System.Drawing.Color]::FromArgb(217, 119, 6)

$brushDark  = New-Object System.Drawing.SolidBrush($colDark)
$brushMuted = New-Object System.Drawing.SolidBrush($colMuted)

# Outer frame
$framePen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(203, 213, 225), 3)
$g.DrawRectangle($framePen, 16, 16, $width - 32, $height - 32)
$framePen.Dispose()

# Title & Subtitle
$g.DrawString("Arsitektur Topologi Leaf-Spine SDN (Opsi 4 - Kelompok 2 / 23-GAB-02)", $fontTitle, $brushDark, ($width / 2), 62, $sfCenter)
$g.DrawString("Sumber: M. Sultan et al. (2020), arXiv:2009.08492 (Section III.A: 5 Spine x 3 Leaf = 8 Switch, 15 Link)  |  Controller: Ryu OpenFlow 1.3 (STP)", $fontSubtitle, $brushMuted, ($width / 2), 106, $sfCenter)

# Layer background bands
Draw-Card 70 400 2260 225 16 $colBandBg $colBandBd 2
$g.DrawString("SPINE LAYER (5 Switches)", $fontBand, (New-Object System.Drawing.SolidBrush($colSpineBd)), 95, 428, $sfLeft)

Draw-Card 70 845 2260 225 16 $colBandBg $colBandBd 2
$g.DrawString("LEAF LAYER (3 Switches)", $fontBand, (New-Object System.Drawing.SolidBrush($colLeafBd)), 95, 873, $sfLeft)

Draw-Card 70 1140 2260 215 16 $colBandBg $colBandBd 2
$g.DrawString("HOST LAYER (6 Hosts)", $fontBand, (New-Object System.Drawing.SolidBrush($colHostBd)), 95, 1168, $sfLeft)

# Coordinates
$spineXs = @(320, 760, 1200, 1640, 2080)
$spineYTop = 465
$spineH = 125
$spineW = 280
$spineYBot = $spineYTop + $spineH

$leafXs = @(520, 1200, 1880)
$leafYTop = 910
$leafH = 125
$leafW = 300
$leafYBot = $leafYTop + $leafH

$hostXs = @(360, 680, 1040, 1360, 1720, 2040)
$hostYTop = 1205
$hostH = 115
$hostW = 230

# Control Plane dashed lines (routed outside layer boxes so no label/link overlap)
$ctrlPen = New-Object System.Drawing.Pen($colCtrlBd, 3.2)
$ctrlPen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$g.DrawLine($ctrlPen, 1200, 285, 1200, 355)
$g.DrawLine($ctrlPen, 42, 355, 2358, 355)
foreach ($sx in $spineXs) {
    $g.DrawLine($ctrlPen, $sx, 355, $sx, $spineYTop)
}
# Left side drop to s6 (Leaf-1) & s7 (Leaf-2)
$g.DrawLine($ctrlPen, 42, 355, 42, 972)
$g.DrawLine($ctrlPen, 42, 972, 370, 972)
$g.DrawLine($ctrlPen, 42, 1072, 1200, 1072)
$g.DrawLine($ctrlPen, 1200, 1072, 1200, $leafYBot)
# Right side drop to s8 (Leaf-3)
$g.DrawLine($ctrlPen, 2358, 355, 2358, 972)
$g.DrawLine($ctrlPen, 2358, 972, 2030, 972)
$ctrlPen.Dispose()

# Data Plane: 15 Full Bipartite Mesh Links (Spine <-> Leaf)
$meshPen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(195, 51, 65, 85), 3.6)
foreach ($lx in $leafXs) {
    foreach ($sx in $spineXs) {
        $g.DrawLine($meshPen, $lx, $leafYTop, $sx, $spineYBot)
    }
}
$meshPen.Dispose()

# Highlight example Link s6-s1 subtle indicator? No, keep all 15 clean and uniform!

# Access Links (Leaf <-> Host)
$accPen = New-Object System.Drawing.Pen($colHostBd, 4)
$g.DrawLine($accPen, 480, $leafYBot, $hostXs[0], $hostYTop)
$g.DrawLine($accPen, 560, $leafYBot, $hostXs[1], $hostYTop)
$g.DrawLine($accPen, 1160, $leafYBot, $hostXs[2], $hostYTop)
$g.DrawLine($accPen, 1240, $leafYBot, $hostXs[3], $hostYTop)
$g.DrawLine($accPen, 1840, $leafYBot, $hostXs[4], $hostYTop)
$g.DrawLine($accPen, 1920, $leafYBot, $hostXs[5], $hostYTop)
$accPen.Dispose()

# Ryu Controller Box
Draw-Card 760 155 880 130 18 $colCtrlBg $colCtrlBd 4.5
$g.DrawString("Ryu SDN Controller (c0)", $fontNode, $brushDark, 1200, 198, $sfCenter)
$g.DrawString("OpenFlow 1.3  |  ryu.app.simple_switch_stp_13 (Anti-Loop Layer-2)", $fontSub, (New-Object System.Drawing.SolidBrush($colCtrlBd)), 1200, 245, $sfCenter)

# Draw 5 Spine Switches
for ($i = 0; $i -lt 5; $i++) {
    $cx = $spineXs[$i]
    $x = $cx - ($spineW / 2)
    Draw-Card $x $spineYTop $spineW $spineH 14 $colSpineBg $colSpineBd 4
    Draw-SwitchIcon $cx ($spineYTop + 32) $colSpineBd
    $g.DrawString("s$($i+1)  (Spine-$($i+1))", $fontNode, $brushDark, $cx, $spineYTop + 72, $sfCenter)
    $g.DrawString("DPID: 0000...000$($i+1)", $fontSmall, $brushMuted, $cx, $spineYTop + 102, $sfCenter)
}

# Draw 3 Leaf Switches
for ($i = 0; $i -lt 3; $i++) {
    $cx = $leafXs[$i]
    $x = $cx - ($leafW / 2)
    $swNum = $i + 6
    Draw-Card $x $leafYTop $leafW $leafH 14 $colLeafBg $colLeafBd 4
    Draw-SwitchIcon $cx ($leafYTop + 32) $colLeafBd
    $g.DrawString("s$swNum  (Leaf-$($i+1))", $fontNode, $brushDark, $cx, $leafYTop + 72, $sfCenter)
    $g.DrawString("DPID: 0000...000$swNum", $fontSmall, $brushMuted, $cx, $leafYTop + 102, $sfCenter)
}

# Draw 6 Hosts
$hostLabels = @(
    @{ name="h1 (Client)"; ip="10.0.0.1" },
    @{ name="h2 (BG)";     ip="10.0.0.2" },
    @{ name="h3 (BG)";     ip="10.0.0.3" },
    @{ name="h4 (BG)";     ip="10.0.0.4" },
    @{ name="h5 (Server)"; ip="10.0.0.5" },
    @{ name="h6 (BG)";     ip="10.0.0.6" }
)
for ($i = 0; $i -lt 6; $i++) {
    $cx = $hostXs[$i]
    $x = $cx - ($hostW / 2)
    Draw-Card $x $hostYTop $hostW $hostH 14 $colHostBg $colHostBd 3.5
    Draw-HostIcon $cx ($hostYTop + 30) $colHostBd
    $g.DrawString($hostLabels[$i].name, $fontNode, $brushDark, $cx, $hostYTop + 66, $sfCenter)
    $g.DrawString($hostLabels[$i].ip, $fontSmall, $brushMuted, $cx, $hostYTop + 95, $sfCenter)
}

# Footer Legend & Scenario Box
Draw-Card 70 1385 2260 165 14 ([System.Drawing.Color]::FromArgb(241, 245, 249)) ([System.Drawing.Color]::FromArgb(203, 213, 225)) 2.5

$g.DrawString("Keterangan & Ringkasan Skenario Pengujian:", $fontNode, $brushDark, 105, 1422, $sfLeft)

# Legend swatches
$p1 = New-Object System.Drawing.Pen($colCtrlBd, 4); $p1.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$g.DrawLine($p1, 105, 1468, 185, 1468); $p1.Dispose()
$g.DrawString("Control Plane (OpenFlow 1.3)", $fontSub, $brushDark, 200, 1468, $sfLeft)

$p2 = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(51, 65, 85), 4)
$g.DrawLine($p2, 570, 1468, 650, 1468); $p2.Dispose()
$g.DrawString("15 Link Full Bipartite Mesh (Spine <-> Leaf)", $fontSub, $brushDark, 665, 1468, $sfLeft)

$p3 = New-Object System.Drawing.Pen($colHostBd, 4)
$g.DrawLine($p3, 1180, 1468, 1260, 1468); $p3.Dispose()
$g.DrawString("Access Link (Leaf <-> Host)", $fontSub, $brushDark, 1275, 1468, $sfLeft)

$g.DrawString("• Skenario 1 (Baseline): h1 -> h5 (2-hop via Spine)     • Skenario 2 (Background East-West): h1 -> h5 + h2 -> h6 & h3 -> h4     • Skenario 3 (Link Failure): Putus 1 link aktif (mis. s6-s1) + ukur konvergensi STP", $fontSub, $brushMuted, 105, 1515, $sfLeft)

$outPath = "C:\Users\Pongo\Documents\SDN TUBES\diagrams\topologi_leaf_spine_rancangan.png"
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose()
$bmp.Dispose()
Write-Output "Saved: $outPath"
