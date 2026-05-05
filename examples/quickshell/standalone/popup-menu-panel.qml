import QtQuick
import QtQuick.Layouts
import Quickshell

ShellRoot {
    PanelWindow {
        id: panel
        property bool menuOpen: false

        anchors {
            top: true
            right: true
        }

        margins {
            top: 28
            right: 28
        }

        implicitWidth: button.width
        implicitHeight: button.height
        exclusionMode: ExclusionMode.Ignore
        color: "transparent"

        Rectangle {
            id: button
            width: 128
            height: 34
            radius: 5
            color: hitbox.pressed ? "#5a311c" : (hitbox.containsMouse ? "#2a1b12" : "#1a120d")
            border.color: panel.menuOpen ? "#d58a3a" : "#6f4931"
            border.width: 1

            Text {
                anchors.centerIn: parent
                text: panel.menuOpen ? "Close" : "Menu"
                color: "#ead8b7"
                font.pixelSize: 13
                font.bold: true
            }

            MouseArea {
                id: hitbox
                // action-hitbox:popup-toggle
                anchors.fill: parent
                hoverEnabled: true
                cursorShape: Qt.PointingHandCursor
                onClicked: panel.menuOpen = !panel.menuOpen
            }
        }

        PopupWindow {
            id: menu
            anchor.window: panel
            anchor.rect.x: -220
            anchor.rect.y: button.height + 8
            width: 220
            height: menuCard.implicitHeight
            visible: panel.menuOpen
            grabFocus: true
            color: "transparent"

            Rectangle {
                id: menuCard
                implicitWidth: 220
                implicitHeight: choices.implicitHeight + 24
                radius: 8
                color: "#15100c"
                border.color: "#6f4931"
                border.width: 1

                ColumnLayout {
                    id: choices
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 8

                    Repeater {
                        model: ["Inventory", "Rest at Bonfire", "Settings"]
                        delegate: Rectangle {
                            required property string modelData
                            Layout.fillWidth: true
                            implicitHeight: 28
                            radius: 4
                            color: rowHitbox.containsMouse ? "#2a1b12" : "transparent"
                            border.color: rowHitbox.containsMouse ? "#d58a3a" : "#3a2a20"
                            border.width: 1

                            Text {
                                anchors.centerIn: parent
                                text: modelData
                                color: "#ead8b7"
                                font.pixelSize: 12
                            }

                            MouseArea {
                                id: rowHitbox
                                // action-hitbox:popup-row
                                anchors.fill: parent
                                hoverEnabled: true
                                onClicked: panel.menuOpen = false
                            }
                        }
                    }
                }
            }
        }
    }
}
