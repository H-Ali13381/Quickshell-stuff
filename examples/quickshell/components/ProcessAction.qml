import QtQuick
import Quickshell.Io

Rectangle {
    id: root

    property string label: "Run"
    property var command: []
    property bool armed: false
    property bool running: process.running
    readonly property bool actionable: armed && command.length > 0

    signal rejected(string reason)
    signal launched()

    width: 128
    height: 34
    radius: 5
    color: hitbox.pressed ? "#5a311c" : (hitbox.containsMouse ? "#2a1b12" : "#1a120d")
    border.color: actionable ? "#d58a3a" : "#6f4931"
    border.width: 1
    opacity: actionable ? 1.0 : 0.55

    Process {
        id: process
        command: root.command
    }

    Text {
        anchors.centerIn: parent
        text: root.label
        color: "#ead8b7"
        font.pixelSize: 13
        font.bold: true
    }

    MouseArea {
        id: hitbox
        // action-hitbox:process-action
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: root.actionable ? Qt.PointingHandCursor : Qt.ForbiddenCursor
        onClicked: {
            if (!root.armed) {
                root.rejected("process action is not armed")
                return
            }
            if (root.command.length === 0) {
                root.rejected("process action has no argv command")
                return
            }
            process.startDetached()
            root.launched()
        }
    }
}
