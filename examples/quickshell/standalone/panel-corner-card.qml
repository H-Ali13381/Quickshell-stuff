import QtQuick
import QtQuick.Layouts
import Quickshell
import Quickshell.Wayland

ShellRoot {
    PanelWindow {
        id: panel

        anchors {
            top: true
            right: true
        }

        margins {
            top: 32
            right: 32
        }

        implicitWidth: card.implicitWidth
        implicitHeight: card.implicitHeight
        exclusionMode: ExclusionMode.Ignore
        color: "transparent"

        Rectangle {
            id: card
            implicitWidth: 340
            implicitHeight: 118
            radius: 10
            color: "#15100c"
            border.color: "#6f4931"
            border.width: 1

            SystemClock {
                id: clock
                precision: SystemClock.Seconds
            }

            Rectangle {
                anchors.left: parent.left
                anchors.right: parent.right
                anchors.top: parent.top
                height: 2
                color: "#d58a3a"
                opacity: 0.85
            }

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 16
                spacing: 8

                Text {
                    text: "Ember Clock"
                    color: "#ead8b7"
                    font.pixelSize: 14
                    font.bold: true
                }

                Text {
                    text: Qt.formatDateTime(clock.date, "hh:mm:ss")
                    color: "#ead8b7"
                    font.pixelSize: 30
                    font.bold: true
                }

                Text {
                    text: "PanelWindow: top/right anchors, margins, transparent shell surface"
                    color: "#8f7861"
                    font.pixelSize: 11
                }
            }
        }
    }
}
