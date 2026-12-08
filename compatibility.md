# Compatibility of OnePlus Kernels

## 0. Picking the right ZIP

A kernel ZIP is named `AK3_<device>_<GKI branch>-<kernel version>_<root>_<root build>_NMS_<NoMount version>.zip`,
for example `AK3_OP-SNAPDRAGON_android16-6.12.69_KSUN_33749_NMS_1.36.8.zip`.

Run `uname -r` on the device and match the **whole** string, field for field, against the
`uname -r` column of the release you are downloading from:

```
6.12.23-android16-5-gb2a876903b49-ab14541642-4k
|       |         | |
|       |         | +- AOSP build: which firmware revision it was cut for
|       |         +--- KMI generation: decides whether your vendor modules load
|       +------------- GKI branch
+--------------------- sublevel
```

The sublevel on its own is **not** enough. On the OnePlus 15 every 6.12 ZIP reads
`android16` and they differ only past that:

| ZIP | `uname -r` | OxygenOS build |
|---|---|---|
| `AK3_OP15_android16-6.12.23_...` | `6.12.23-android16-5-...` | 16.0.10.500 |
| `AK3_OP15_android16-6.12.58_...` | `6.12.58-android16-6-...` | 16.0.10.601 |
| `AK3_OP-SNAPDRAGON_android16-6.12.69_...` | `6.12.69-android16-6-...` | 17.0.0.105 |

`OP-SNAPDRAGON` is one build for the OnePlus 15, 15T, 15R, Ace 6T, Pad 3 Pro and Pad 4. Its 6.12.81 and 6.12.92 ZIPs report the same `6.12.69-android16-6-...` and need the same firmware.

OnePlus crossed KMI generation 5 -> 6 at 16.0.10.601, and every vendor module is
`modversions`, so a ZIP from the wrong side of that line loads none of them and the device
dies at the splash screen. Flashing stock `init_boot` does not undo it -- the kernel lives
in `boot`, so restore stock `boot` instead.

The ZIP checks this itself and aborts before the partition is touched, printing the two
banners it compared. To cross-flash deliberately (see the non-OnePlus list below), set
`do.check_boot_version=0` in `anykernel.sh` inside the ZIP.
## 1. OnePlus Devices

<table>
  <tr>
    <th> :warning: </th>
    <th> All the Kernels are built on <a href="https://github.com/OnePlusOSS/">OnePlus Official Source</a> and are expected to work only on Stock roms!!!</th>
  </tr>
</table>

 - The kernels cover OxygenOS and ColorOS 16 and 17.
 - After a major OTA (16 to 17), check `uname -r` again before flashing: the new ROM usually brings a new kernel.

## 2. Non-OnePlus Devices
### List of verified devices 
<table>
  <tr>
    <th> :warning: </th>
    <th> We expect all users who wants to test OnePlus Kernels on Non-OnePlus Phones to first disable dm-verity and verification using fastboot or other means.</th>
  </tr>
</table>

 - If your device is not in list, please select the device which is most similar and matches the kernel version (androidXX-YY.ZZ.AAA). AAA must be atleast same or greater. XX-YY.ZZ must match exactly. More Information on this can be read @<a href="https://kernelsu.org/guide/installation.html#kmi">KernelSU.org</a>.
 - Thanks to our community users at <a href="https://t.me/WildKernelsTG">WildKernels</a> for helping us compile the list.
 - We request more users come forward help us keep the list updated. 
 - I'm sure more devices from other brands are also supported.
<table>
	<tr> 
		<th align="center"> Device Name </th>
		<th align="center"> Working Kernel Device Name </th>
	    <th align="center"> Current Kernel Version </th>
	</tr>
	<tr> 
		<td align="center"> Poco X7 Pro(used to work before)<br>Realme GT 7 Pro </td>
		<td align="center"> OnePlus 13<br>OnePlus Ace 5 Pro </td>
		<td align="center"> android15-6.6.89<br>android15-6.6.89 </td>
	</tr>
	<tr> 
		<td align="center"> Realme GT Neo 5SE<br>Realme GT Neo 5 </td>
		<td align="center"> OnePlus 10T<br>OnePlus 10 Pro<br>OnePlus Ace 2<br>OnePlus 11r (Partially) </td>
		<td align="center"> android12-5.10.226<br>android12-5.10.226<br>android12-5.10.226<br>android12-5.10.209 </td>
	</tr>
	<tr> 
		<td align="center"> Realme GT 5<br>Poco F6 Pro </td>
		<td align="center"> OnePlus 11<br>OnePlus 11 </td>
		<td align="center"> android13-5.15.167<br>android13-5.15.180 </td>
	</tr>
	<tr> 
		<td align="center"> Realme GT Neo 6SE<br>Realme GT Neo 6T </td>
		<td align="center"> OnePlus Nord 4 </td>
		<td align="center"> android14-6.1.118 </td>
	</tr>
	<tr> 
		<td align="center"> Realme GT 2 Pro </td>
		<td align="center"> OnePlus 10 Pro </td>
		<td align="center"> android12-5.10.226 </td>
	</tr>
	<tr> 
		<td align="center"> Poco F8 Ultra </td>
		<td align="center"> OnePlus 15 </td>
		<td align="center"> android16-6.12.23 </td>
	</tr>
	<tr> 
		<td align="center"> MI 12T Pro </td>
		<td align="center"> OnePlus 10T</td>
		<td align="center"> android12-5.10.226<br>android12-5.10.236</td>
	</tr>
</table>
