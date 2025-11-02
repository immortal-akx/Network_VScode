## 推荐的最终解决方案

请运行这个完整的脚本来获取原始的 HTTP 响应：

powershell

```
# 方法1：使用 WebClient（最简单）
try {
    $webClient = New-Object System.Net.WebClient
    $webClient.Headers.Add("User-Agent", "PowerShell-HTTP-Test")
    $rawHtml = $webClient.DownloadString("http://httpbin.org/")
    $rawHtml | Out-File -FilePath "raw_html_response.txt" -Encoding UTF8
    Write-Host "方法1成功！保存为 raw_html_response.txt"
} catch {
    Write-Host "方法1失败: $($_.Exception.Message)"
}

# 方法2：使用原始 TCP（获取完整协议）
try {
    $tcpClient = New-Object System.Net.Sockets.TcpClient("httpbin.org", 80)
    $stream = $tcpClient.GetStream()
    $writer = New-Object System.IO.StreamWriter($stream)
    $reader = New-Object System.IO.StreamReader($stream)
    
    $httpRequest = "GET / HTTP/1.1`r`nHost: httpbin.org`r`nUser-Agent: PowerShell-Test`r`nAccept: */*`r`n`r`n"
    $writer.Write($httpRequest)
    $writer.Flush()
    
    Start-Sleep -Milliseconds 2000
    $rawProtocol = $reader.ReadToEnd()
    $rawProtocol | Out-File -FilePath "raw_http_protocol.txt" -Encoding UTF8
    
    $writer.Close()
    $reader.Close()
    $tcpClient.Close()
    Write-Host "方法2成功！保存为 raw_http_protocol.txt"
} catch {
    Write-Host "方法2失败: $($_.Exception.Message)"
}

# 显示文件信息
Write-Host "`n生成的文件:" -ForegroundColor Yellow
Get-ChildItem *.txt | Select-Object Name, Length
```



## 预期结果

运行上述脚本后，您应该得到：

1. **raw_html_response.txt** - 包含原始的 HTML 内容
2. **raw_http_protocol.txt** - 包含完整的 HTTP 协议交互（响应头 + 响应体）

现在您应该能看到真正的原始 HTTP 响应报文了！



-------



您可以直接将整个代码块复制粘贴到 PowerShell 中运行。以下是详细步骤：

## 运行方法

### 方法一：直接复制粘贴（推荐）

1. **选中整个代码块**（从 `# 方法1：使用 WebClient（最简单）` 到最后的 `Get-ChildItem *.txt | Select-Object Name, Length`）
2. **右键复制** 或按 `Ctrl + C`
3. **切换到 PowerShell 窗口**
4. **右键粘贴** 或按 `Ctrl + V`
5. **按回车键执行**

### 方法二：保存为脚本文件运行

1. **创建脚本文件**：

powershell

```
# 将脚本保存到文件
@'
# 方法1：使用 WebClient（最简单）
try {
    $webClient = New-Object System.Net.WebClient
    $webClient.Headers.Add("User-Agent", "PowerShell-HTTP-Test")
    $rawHtml = $webClient.DownloadString("http://httpbin.org/")
    $rawHtml | Out-File -FilePath "raw_html_response.txt" -Encoding UTF8
    Write-Host "方法1成功！保存为 raw_html_response.txt"
} catch {
    Write-Host "方法1失败: $($_.Exception.Message)"
}

# 方法2：使用原始 TCP（获取完整协议）
try {
    $tcpClient = New-Object System.Net.Sockets.TcpClient("httpbin.org", 80)
    $stream = $tcpClient.GetStream()
    $writer = New-Object System.IO.StreamWriter($stream)
    $reader = New-Object System.IO.StreamReader($stream)
    
    $httpRequest = "GET / HTTP/1.1`r`nHost: httpbin.org`r`nUser-Agent: PowerShell-Test`r`nAccept: */*`r`n`r`n"
    $writer.Write($httpRequest)
    $writer.Flush()
    
    Start-Sleep -Milliseconds 2000
    $rawProtocol = $reader.ReadToEnd()
    $rawProtocol | Out-File -FilePath "raw_http_protocol.txt" -Encoding UTF8
    
    $writer.Close()
    $reader.Close()
    $tcpClient.Close()
    Write-Host "方法2成功！保存为 raw_http_protocol.txt"
} catch {
    Write-Host "方法2失败: $($_.Exception.Message)"
}

# 显示文件信息
Write-Host "`n生成的文件:" -ForegroundColor Yellow
Get-ChildItem *.txt | Select-Object Name, Length
'@ | Out-File -FilePath "get_http.ps1" -Encoding UTF8
```



1. **运行脚本**：

powershell

```
# 执行脚本
.\get_http.ps1
```

![](C:\Users\19113\Desktop\Network_VScode\tmp.png)



-------



![](C:\Users\19113\Desktop\Network_VScode\Path.png)



非常好！您已经成功获取了三种不同格式的 HTTP 响应。让我为您分析一下这些结果：

## 结果分析

### 1. **response.txt** - PowerShell 对象格式

- 这是 PowerShell 的 `Invoke-WebRequest`（别名 curl）返回的**解析后对象**
- 包含了结构化数据：状态码、头部、内容、链接等
- **不是原始 HTTP 协议格式**

### 2. **raw_html_response.txt** - 纯 HTML 内容

- 只包含响应体（HTML 内容）
- 不包含 HTTP 响应头
- 文件大小：9593 字节

### 3. **raw_http_protocol.txt** - ✅ **完整的原始 HTTP 响应**

- 包含完整的 HTTP 协议交互
- **响应头 + 空行 + 响应体**
- 这正是您最初想要看到的原始 HTTP 响应报文！

## 原始 HTTP 响应报文解析

让我们仔细看看 `raw_http_protocol.txt` 中的完整 HTTP 响应：

### HTTP 响应头：

text

```
HTTP/1.1 200 OK
Date: Sun, 02 Nov 2025 14:45:26 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 9593
Connection: keep-alive
Server: gunicorn/19.9.0
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true
```



### 空行：

（响应头与响应体之间的空行）

### HTTP 响应体：

text

```
<!DOCTYPE html>
<html lang="en">
<head>
    ... [完整的 HTML 内容]
</html>
```



## 技术要点总结

1. **HTTP 协议结构**：
   - 状态行：`HTTP/1.1 200 OK`
   - 响应头：`Content-Type`, `Content-Length` 等
   - 空行：分隔头部和主体
   - 响应体：实际的内容（HTML）
2. **服务器信息**：
   - 服务器：`gunicorn/19.9.0`
   - 内容类型：`text/html; charset=utf-8`
   - 内容长度：9593 字节
3. **CORS 头部**：
   - `Access-Control-Allow-Origin: *` - 允许任何域访问
   - `Access-Control-Allow-Credentials: true` - 允许携带凭证

## 您成功验证的内容

✅ **HTTP GET 请求的完整流程**
✅ **原始 HTTP 响应报文格式**
✅ **状态码 200 OK 的含义**
✅ **HTTP 头部字段的作用**
✅ **响应体与响应头的分隔**
✅ **不同工具获取 HTTP 响应的差异**

