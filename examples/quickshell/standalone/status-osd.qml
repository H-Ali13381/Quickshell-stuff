import QtQuick
import QtQuick.Layouts
import Quickshell

ShellRoot {
    Scope {
        id: root
        property bool shouldShowOsd: true
        property real value: 0.66

        Timer {
            id: hideTimer
            interval: 1200
            repeat: false
            running: false
            onTriggered: root.shouldShowOsd = false
        }

        LazyLoader {
            active: root.shouldShowOsd

            PanelWindow {
                anchors.bottom: true
                margins.bottom: screen.height / 5
                exclusiveZone: 0
                implicitWidth: 360
                implicitHeight: 54
                color: "transparent"

                // Passive OSD: allow all clicks to pass through the overlay.
                mask: Region {}

                Rectangle {
                    anchors.fill: parent
                    radius: height / 2
                    color: "#c015100c"
                    border.color: "#6f4931"
                    border.width: 1

                    RowLayout {
                        anchors.fill: parent
                        anchors.leftMargin: 16
                        anchors.rightMargin: 18
                        spacing: 12

                        Text {
                            text: "EMBER"
                            color: "#ead8b7"
                            font.pixelSize: 12
                            font.bold: true
                        }

                        Rectangle {
                            id: track
                            Layout.fillWidth: true
                            implicitHeight: 10
                            radius: 5
                            color: "#2a1b12"

                            Rectangle {
                                anchors.left: parent.left
                                anchors.top: parent.top
                                anchors.bottom: parent.bottom
                                width: parent.width * Math.max(0, Math.min(1, root.value))
                                radius: parent.radius
                                color: "#d58a3a"
                            }
                        }

                        Text {
                            text: `${Math.round(root.value * 100)}%`
                            color: "#ead8b7"
                            font.pixelSize: 12
                        }
                    }
                }
            }
        }
    }
}
